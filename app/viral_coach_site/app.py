"""FastAPI app for viralcoach.mikee.ai.

Routes:
  GET/HEAD  /                       → landing page
  GET       /thanks                 → post-opt-in page (download or "confirm" message)
  POST      /opt-in                 → capture email, send download link
  GET       /confirm/<token>        → confirm double-opt-in (if enabled)
  GET       /download/<token>       → serve the bundle zip (token-gated)
  GET       /unsubscribe            → static unsubscribe form
  POST      /unsubscribe            → remove subscriber
  GET       /privacy                → privacy policy
  GET       /robots.txt             → crawler policy
  GET       /favicon.ico            → favicon
  GET       /healthz                → health check
  GET       /admin                  → operator metrics (token-protected)
"""
from __future__ import annotations

import asyncio
import hashlib
import logging
import re
from pathlib import Path
from typing import Optional

import markdown as md
from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse, PlainTextResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from jinja2 import Environment, FileSystemLoader, select_autoescape
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from slowapi.util import get_remote_address
from starlette.middleware.base import BaseHTTPMiddleware

from . import convertkit, drip, emailer, storage, tokens
from .settings import settings


HERE = Path(__file__).parent
STATIC_DIR = HERE.parent / "static"
TEMPLATES_DIR = HERE.parent / "templates"
COURSE_DIR = HERE.parent / "course"  # mounted from host ../course in docker-compose


# ---------- security headers middleware ----------

class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Defense-in-depth headers. Cloudflare adds some by default; this layer
    is for when traffic bypasses CF or for stricter defaults."""

    async def dispatch(self, request, call_next):
        response = await call_next(request)
        h = response.headers
        h.setdefault("X-Content-Type-Options", "nosniff")
        h.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        h.setdefault("Permissions-Policy", "geolocation=(), microphone=(), camera=()")
        # HSTS — Cloudflare may already set this, but it's idempotent.
        h.setdefault(
            "Strict-Transport-Security", "max-age=31536000; includeSubDomains"
        )
        # CSP — permissive enough for Google Fonts. Tighten if we drop fonts.
        h.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; "
            "script-src 'self'; "
            "style-src 'self' https://fonts.googleapis.com; "
            "font-src 'self' https://fonts.gstatic.com data:; "
            "img-src 'self' data:; "
            "connect-src 'self'; "
            "form-action 'self'; "
            "frame-ancestors 'none'; "
            "base-uri 'self'",
        )
        h.setdefault("X-Frame-Options", "DENY")
        return response


# ---------- app + middleware ----------

app = FastAPI(title="ScriptKit", docs_url=None, redoc_url=None, openapi_url=None)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(levelname)s %(message)s")


@app.on_event("startup")
async def _start_drip_loop():
    asyncio.create_task(drip.drip_loop(interval=300))

# Use cf-connecting-ip from Cloudflare when present, fall back to remote address.
def _client_key(request: Request) -> str:
    cf = request.headers.get("cf-connecting-ip")
    if cf:
        return cf
    return get_remote_address(request)


limiter = Limiter(key_func=_client_key)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)
app.add_middleware(SecurityHeadersMiddleware)

# Email template engine (Jinja2)
_env = Environment(
    loader=FileSystemLoader(str(TEMPLATES_DIR)),
    autoescape=select_autoescape(["html", "xml"]),
)


# ---------- helpers ----------

EMAIL_RE = re.compile(r"^[^@\s]{1,64}@[^@\s]{1,253}\.[^@\s]{2,63}$")
SLUG_RE = re.compile(r"^[0-9a-zA-Z][0-9a-zA-Z_-]{0,80}$")


def _hash_ip(ip: Optional[str]) -> str:
    if not ip:
        return ""
    return hashlib.sha256((ip + settings.token_secret).encode("utf-8")).hexdigest()[:32]


def _render_email(template_name: str, **ctx) -> str:
    return _env.get_template(template_name).render(**ctx)


def _public_url(path: str) -> str:
    return settings.public_base_url.rstrip("/") + path


def _send_download_email(email: str) -> None:
    dl_token = tokens.make(email, "download")
    dl_url = _public_url(f"/download/{dl_token}")
    html = _render_email(
        "download-email.html.j2",
        email=email,
        download_url=dl_url,
        base_url=settings.public_base_url,
        unsubscribe_url=_public_url(f"/unsubscribe?email={email}"),
    )
    emailer.send(
        to=email,
        subject="Your ScriptKit download link",
        html=html,
    )


def _send_confirm_email(email: str) -> None:
    cf_token = tokens.make(email, "confirm", ttl=86400)
    cf_url = _public_url(f"/confirm/{cf_token}")
    html = _render_email(
        "confirm-email.html.j2", email=email, confirm_url=cf_url
    )
    emailer.send(
        to=email,
        subject="Confirm your email to get ScriptKit",
        html=html,
    )


# ---------- routes ----------

@app.get("/healthz")
@app.head("/healthz")
async def healthz():
    return {"ok": True, "version": "0.1.1"}


@app.api_route("/", methods=["GET", "HEAD"], response_class=HTMLResponse)
async def index():
    return (STATIC_DIR / "index.html").read_text()


@app.api_route("/thanks", methods=["GET", "HEAD"], response_class=HTMLResponse)
async def thanks(token: Optional[str] = None, confirm: Optional[str] = None):
    html = (STATIC_DIR / "thanks.html").read_text()
    if token:
        html = html.replace(
            "<!-- DOWNLOAD_SLOT -->",
            f'<a class="btn btn-primary" href="/download/{token}">'
            f'Download scriptkit.zip</a>',
        )
    elif confirm:
        html = html.replace(
            "<!-- DOWNLOAD_SLOT -->",
            '<p style="margin:0;">Check your inbox for the confirmation email. '
            'Once you click the link in there, your download is ready.</p>',
        )
    else:
        # Direct visit, no flow context — point them back to /
        html = html.replace(
            "<!-- DOWNLOAD_SLOT -->",
            '<p style="margin:0;">Your download link was emailed to you. '
            'Need to start over? <a href="/">Back to the form</a>.</p>',
        )
    return html


@app.post("/opt-in")
@limiter.limit("10/minute")
async def opt_in(
    request: Request,
    email: str = Form(...),
    source: str = Form(""),
):
    email = email.strip().lower()
    if not EMAIL_RE.match(email) or len(email) > 254:
        raise HTTPException(status_code=400, detail="invalid email")

    ip_hash = _hash_ip(request.client.host if request.client else None)
    ua = request.headers.get("user-agent", "")[:200]
    referrer = request.headers.get("referer", "")[:300]

    confirmed = not settings.require_confirmation
    try:
        storage.add_subscriber(
            email,
            source=source[:60],
            referrer=referrer,
            ip_hash=ip_hash,
            user_agent=ua,
            confirmed=confirmed,
        )
    except Exception:
        # Storage failure shouldn't reveal internals to the client.
        raise HTTPException(status_code=500, detail="storage error")

    # Forward to ESP best-effort, never block on it.
    try:
        await convertkit.maybe_forward(email)
    except Exception:
        pass

    try:
        if settings.require_confirmation:
            _send_confirm_email(email)
            return RedirectResponse(url="/thanks?confirm=1", status_code=303)
        _send_download_email(email)
    except Exception:
        # Email failed — still let them proceed with a direct download link.
        pass

    dl_token = tokens.make(email, "download")
    return RedirectResponse(url=f"/thanks?token={dl_token}", status_code=303)


@app.get("/confirm/{token}")
async def confirm(token: str):
    email = tokens.parse(token, expected_kind="confirm")
    if not email:
        raise HTTPException(status_code=400, detail="invalid or expired link")
    storage.confirm(email)
    try:
        _send_download_email(email)
    except Exception:
        pass
    dl_token = tokens.make(email, "download")
    return RedirectResponse(url=f"/thanks?token={dl_token}", status_code=303)


@app.get("/download/{token}")
@limiter.limit("60/hour")
async def download(request: Request, token: str):
    email = tokens.parse(token, expected_kind="download")
    if not email:
        raise HTTPException(status_code=400, detail="invalid or expired link")
    if not storage.get(email):
        raise HTTPException(status_code=403, detail="unknown subscriber")
    if not settings.bundle_path.exists():
        raise HTTPException(
            status_code=503,
            detail="bundle not built yet — run bundle/build.sh on the server",
        )
    storage.bump_download(email)
    return FileResponse(
        settings.bundle_path,
        media_type="application/zip",
        filename=settings.bundle_path.name,
    )


# ---------- unsubscribe ----------

@app.get("/unsubscribe", response_class=HTMLResponse)
async def unsubscribe_get(email: Optional[str] = None):
    safe = (email or "").replace('"', "&quot;").replace("<", "&lt;")[:254]
    return _simple_page(
        title="Unsubscribe",
        body=f"""
        <h1>Unsubscribe</h1>
        <p>One-click unsubscribe. Your email is removed from this site's list immediately. We don't ask why.</p>
        <form method="post" action="/unsubscribe">
          <input type="email" name="email" required value="{safe}" placeholder="your@email.com">
          <button type="submit" class="btn btn-primary">Unsubscribe</button>
        </form>
        <p style="margin-top:24px;"><a href="/">← back to the site</a></p>
        """,
    )


@app.post("/unsubscribe", response_class=HTMLResponse)
@limiter.limit("10/minute")
async def unsubscribe_post(request: Request, email: str = Form(...)):
    email = email.strip().lower()
    if EMAIL_RE.match(email):
        storage.unsubscribe(email)  # idempotent, no error if not found
    return _simple_page(
        title="Unsubscribed",
        body="""
        <h1>You're out.</h1>
        <p>If your email was on the list, it has been removed. You won't get any more email from this site.</p>
        <p style="margin-top:24px;"><a href="/">← back to the site</a></p>
        """,
    )


# ---------- privacy ----------

@app.get("/privacy", response_class=HTMLResponse)
async def privacy():
    body = """
    <article class="lesson">
      <h1>Privacy.</h1>
      <p>Short version: this site stores your email if you opt in, sends you the download link plus a short 5-email course sequence, and lets you remove yourself at any time.</p>

      <h2>What we collect</h2>
      <ul>
        <li>Your email address (only if you submit the opt-in form).</li>
        <li>The source label of where on the page you opted in from (e.g., "hero" or "footer").</li>
        <li>The referring page (HTTP <code>Referer</code> header — usually empty or the previous page on this site).</li>
        <li>Your User-Agent string.</li>
        <li>A salted SHA-256 hash of your IP address (used only for spam-defense rate limiting; the raw IP is not stored).</li>
        <li>A count of how many times you've downloaded the bundle.</li>
        <li>Timestamps.</li>
      </ul>

      <h2>What we don't collect</h2>
      <ul>
        <li>No third-party analytics.</li>
        <li>No advertising trackers.</li>
        <li>No tracking pixels in the welcome emails.</li>
        <li>No cookies on this site (the server doesn't set any).</li>
      </ul>

      <h2>What we do with it</h2>
      <ul>
        <li>Send you the download link.</li>
        <li>Send you the 5-day welcome sequence (one short email per day for 5 days, then nothing).</li>
        <li>Reply to you if you reply to one of those emails.</li>
      </ul>

      <h2>Sharing</h2>
      <p>If you've opted in, your email is also synced to the operator's email service provider (Resend) so the welcome sequence can drip. It is not shared with anyone else.</p>

      <h2>Deletion</h2>
      <p>One-click unsubscribe at <a href="/unsubscribe">/unsubscribe</a>. Email <a href="mailto:hi@mikee.ai">hi@mikee.ai</a> if you also want your row deleted from the database (vs. just marked unsubscribed).</p>

      <h2>Cloudflare</h2>
      <p>This site is fronted by Cloudflare for TLS and DDoS protection. Cloudflare may log connection metadata per their own privacy policy.</p>

      <p style="margin-top:32px; color:#888;">Last updated 2026-05-18.</p>
    </article>
    """
    return _layout_page(
        title="Privacy — ScriptKit",
        description="What ScriptKit stores, what it doesn't, and how to leave.",
        body=body,
        cta_source="privacy-footer",
        show_top_cta=False,
    )


# ---------- course (markdown-rendered) ----------

_MD = md.Markdown(
    extensions=["fenced_code", "tables", "codehilite"],
    extension_configs={"codehilite": {"guess_lang": False, "css_class": "codehilite"}},
)

SLUG_RE = re.compile(r"^[0-9a-zA-Z][0-9a-zA-Z_-]{0,80}$")


def _list_lessons() -> list[tuple[str, str, str]]:
    """Return [(slug, title, lede), ...] sorted by filename (numeric prefix)."""
    out: list[tuple[str, str, str]] = []
    if not COURSE_DIR.exists():
        return out
    for p in sorted(COURSE_DIR.glob("*.md")):
        slug = p.stem
        if slug.lower() == "readme":
            continue
        text = p.read_text(encoding="utf-8")
        # title = first h1; lede = first paragraph after it
        title = slug
        lede = ""
        lines = text.splitlines()
        for i, line in enumerate(lines):
            if line.startswith("# "):
                title = line.lstrip("# ").strip()
                # find next non-empty, non-heading line
                for j in range(i + 1, len(lines)):
                    s = lines[j].strip()
                    if s and not s.startswith("#"):
                        lede = s
                        break
                break
        out.append((slug, title, lede))
    return out


def _render_lesson_html(slug: str) -> tuple[str, str]:
    """Return (title, html_body) for the lesson, or raise 404."""
    path = COURSE_DIR / f"{slug}.md"
    try:
        resolved = path.resolve()
        if not str(resolved).startswith(str(COURSE_DIR.resolve()) + "/"):
            raise HTTPException(status_code=400)
    except Exception:
        raise HTTPException(status_code=400)
    if not path.exists():
        raise HTTPException(status_code=404)
    src = path.read_text(encoding="utf-8")
    _MD.reset()
    html = _MD.convert(src)
    title = src.splitlines()[0].lstrip("# ").strip() if src else slug
    return title, html


@app.api_route("/course", methods=["GET", "HEAD"], response_class=HTMLResponse)
async def course_index():
    lessons = _list_lessons()
    cards: list[str] = []
    for i, (slug, title, lede) in enumerate(lessons, 1):
        cards.append(
            f'<a class="lesson-card" href="/course/{slug}">'
            f'<span class="lesson-num">{i:02d}</span>'
            f'<h3>{_h(title)}</h3>'
            f'<p>{_h(lede)}</p>'
            f'</a>'
        )
    body_html = (
        '<section class="course-hero">'
        '<p class="eyebrow">free · 10 lessons · ~5 min each · no signup to read</p>'
        '<h1>The free course.</h1>'
        '<p class="lede">Ten short lessons. Each one teaches one problem and shows the ScriptKit file that solves it. Read in any order. Or download the toolkit and skip the reading.</p>'
        '<form class="optin optin-inline" method="post" action="/opt-in" autocomplete="on" novalidate>'
        '  <input type="hidden" name="source" value="course-index-hero">'
        '  <input type="email" name="email" required placeholder="you@email.com" autocomplete="email" inputmode="email" spellcheck="false" aria-label="email">'
        '  <button type="submit" class="btn btn-primary">Skip the reading — send me the kit</button>'
        '</form>'
        '</section>'
        '<section class="lesson-list">' + "\n".join(cards) + '</section>'
    )
    return _layout_page(
        title="ScriptKit — the free course",
        description="Ten short lessons on short-form scripts that actually work. Plus the toolkit, free.",
        body=body_html,
        cta_source="course-index-footer",
        show_top_cta=False,
    )


@app.api_route("/course/{slug}", methods=["GET", "HEAD"], response_class=HTMLResponse)
async def course_lesson(slug: str):
    if not SLUG_RE.match(slug):
        raise HTTPException(status_code=400)
    title, body = _render_lesson_html(slug)
    # Build prev/next nav
    lessons = _list_lessons()
    slugs = [s for s, _t, _l in lessons]
    try:
        idx = slugs.index(slug)
    except ValueError:
        idx = -1
    prev_html = next_html = ""
    if idx > 0:
        ps, pt, _ = lessons[idx - 1]
        prev_html = f'<a class="lesson-nav-prev" href="/course/{ps}">← {_h(pt)}</a>'
    if 0 <= idx < len(lessons) - 1:
        ns, nt, _ = lessons[idx + 1]
        next_html = f'<a class="lesson-nav-next" href="/course/{ns}">{_h(nt)} →</a>'
    crumb = f'<p class="crumb"><a href="/course">← all lessons</a> · lesson {idx+1 if idx>=0 else "?"} of {len(lessons)}</p>'
    body_html = (
        f'<article class="lesson">'
        f'{crumb}'
        f'{body}'
        f'<nav class="lesson-nav">{prev_html}{next_html}</nav>'
        f'</article>'
    )
    return _layout_page(
        title=f"{title} — ScriptKit",
        description=f"Lesson {idx+1} of {len(lessons)} in the ScriptKit free course.",
        body=body_html,
        cta_source=f"lesson-{slug}-footer",
        show_top_cta=True,
        top_cta_source=f"lesson-{slug}-top",
    )


# ---------- robots / favicon ----------

@app.get("/robots.txt", response_class=PlainTextResponse)
async def robots():
    return (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin\n"
        "Disallow: /opt-in\n"
        "Disallow: /confirm/\n"
        "Disallow: /download/\n"
        f"Sitemap: {_public_url('/sitemap.xml')}\n"
    )


@app.get("/sitemap.xml")
async def sitemap():
    urls = ["/", "/course", "/privacy", "/unsubscribe"]
    for slug, _t, _l in _list_lessons():
        urls.append(f"/course/{slug}")
    body = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        body += f"  <url><loc>{_public_url(u)}</loc></url>\n"
    body += "</urlset>\n"
    return Response(content=body, media_type="application/xml")


@app.get("/favicon.ico")
async def favicon():
    # Map .ico to our SVG (browsers accept it). Cached aggressively at the edge.
    svg = STATIC_DIR / "favicon.svg"
    if svg.exists():
        return FileResponse(svg, media_type="image/svg+xml")
    raise HTTPException(status_code=404)


# ---------- /admin (token-protected) ----------

@app.get("/admin", response_class=HTMLResponse)
async def admin(request: Request):
    token = request.query_params.get("token", "")
    if not token or not _safe_token_eq(token, settings.token_secret):
        raise HTTPException(status_code=404)  # 404 to not advertise its existence

    subs = list(storage.all_subscribers())
    total = len(subs)
    confirmed = sum(1 for s in subs if s.get("confirmed"))
    downloads = sum(int(s.get("download_count") or 0) for s in subs)
    recent = subs[:20]

    rows = "\n".join(
        f"<tr><td>{s['id']}</td><td>{s['email']}</td>"
        f"<td>{s.get('source') or ''}</td>"
        f"<td>{'✓' if s.get('confirmed') else ''}</td>"
        f"<td>{s.get('download_count') or 0}</td>"
        f"<td>{s.get('unsubscribed_at') or ''}</td>"
        f"<td>{s['created_at']}</td></tr>"
        for s in recent
    )

    return _simple_page(
        title="Admin",
        body=f"""
        <h1>Admin</h1>
        <p>{total} subscribers · {confirmed} confirmed · {downloads} downloads</p>
        <h2>Recent (latest 20)</h2>
        <table>
          <thead><tr><th>#</th><th>email</th><th>src</th><th>✓</th><th>dl</th><th>unsub</th><th>created</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
        """,
    )


@app.post("/admin/drip-now")
async def admin_drip_now(request: Request):
    """Manually trigger a drip cycle (token-protected)."""
    token = request.query_params.get("token", "")
    if not token or not _safe_token_eq(token, settings.token_secret):
        raise HTTPException(status_code=404)
    sent = await asyncio.get_event_loop().run_in_executor(None, drip.run_drip_cycle)
    return {"sent": sent}


def _safe_token_eq(a: str, b: str) -> bool:
    import hmac
    return hmac.compare_digest(a.encode("utf-8"), b.encode("utf-8"))


# ---------- shared layouts ----------

def _layout_page(
    *,
    title: str,
    description: str,
    body: str,
    cta_source: str,
    show_top_cta: bool = False,
    top_cta_source: str = "",
) -> str:
    """Render the shared Jinja shell (_layout.html.j2) with the CTA partial."""
    return _env.get_template("_layout.html.j2").render(
        title=title,
        description=description,
        body=body,
        cta_source=cta_source,
        show_top_cta=show_top_cta,
        top_cta_source=top_cta_source,
    )


def _simple_page(*, title: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{_h(title)} — ScriptKit</title>
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="robots" content="noindex,follow">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/styles.css">
</head>
<body>
  <main>
    <section>
    {body}
    </section>
  </main>
  <footer>
    <p><a href="/privacy">privacy</a> · <a href="/unsubscribe">unsubscribe</a> · <a href="/">home</a></p>
  </footer>
</body>
</html>"""


def _h(s: str) -> str:
    return (
        s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        .replace('"', "&quot;")
    )


# ---------- static assets at the root (CRO: clean URLs, fewer redirects) ----------
#
# Cache strategy: HTML pages were already CF DYNAMIC (no edge cache).
# Static assets default to long-cache. We override to short-cache (5 min) so a
# fix shipped at 12:00 propagates by 12:05 at the edge — instead of 4 hours.
# When we know an asset is unchanged forever (favicon, og-image), allow longer.
# Versioned URLs (?v=...) in HTML can be cached aggressively because the URL
# changes on each redeploy.

_STATIC_CACHE_SHORT = "public, max-age=300, must-revalidate"   # 5 min, for code/styles
_STATIC_CACHE_LONG  = "public, max-age=3600"                   # 1 hr, for stable assets


def _static_response(name: str, media_type: str, cache: str) -> FileResponse:
    return FileResponse(
        STATIC_DIR / name,
        media_type=media_type,
        headers={"Cache-Control": cache, "Vary": "Accept-Encoding"},
    )


@app.get("/styles.css")
async def styles_css():
    return _static_response("styles.css", "text/css", _STATIC_CACHE_SHORT)


@app.get("/script.js")
async def script_js():
    return _static_response("script.js", "application/javascript", _STATIC_CACHE_SHORT)


@app.get("/favicon.svg")
async def favicon_svg():
    return _static_response("favicon.svg", "image/svg+xml", _STATIC_CACHE_LONG)


@app.get("/og-image.svg")
async def og_image_svg():
    return _static_response("og-image.svg", "image/svg+xml", _STATIC_CACHE_LONG)


# Also keep /static prefix mounted for any older references.
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
