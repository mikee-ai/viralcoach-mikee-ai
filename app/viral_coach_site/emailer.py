"""Pluggable email sender. Resend (default), SMTP, or console (dev)."""
from __future__ import annotations

import smtplib
import sys
from email.message import EmailMessage
from typing import Optional

import httpx

from .settings import settings


def send(*, to: str, subject: str, html: str, text: Optional[str] = None) -> None:
    """Send one email via whichever provider MAILER is set to."""
    if settings.mailer == "console":
        _send_console(to, subject, html, text)
    elif settings.mailer == "resend":
        _send_resend(to, subject, html, text)
    elif settings.mailer == "smtp":
        _send_smtp(to, subject, html, text)
    else:
        raise RuntimeError(f"Unknown MAILER={settings.mailer!r}")


def _send_console(to: str, subject: str, html: str, text: Optional[str]) -> None:
    print("=" * 60, file=sys.stderr)
    print(f"[email-console] FROM: {settings.mail_from}", file=sys.stderr)
    print(f"[email-console] TO:   {to}", file=sys.stderr)
    print(f"[email-console] SUBJ: {subject}", file=sys.stderr)
    print("-" * 60, file=sys.stderr)
    print((text or html), file=sys.stderr)
    print("=" * 60, file=sys.stderr)


def _send_resend(to: str, subject: str, html: str, text: Optional[str]) -> None:
    if not settings.resend_api_key:
        raise RuntimeError("RESEND_API_KEY not set")
    payload: dict = {
        "from": settings.mail_from,
        "to": [to],
        "subject": subject,
        "html": html,
    }
    if text:
        payload["text"] = text
    r = httpx.post(
        "https://api.resend.com/emails",
        json=payload,
        headers={"Authorization": f"Bearer {settings.resend_api_key}"},
        timeout=15.0,
    )
    if r.status_code >= 300:
        raise RuntimeError(f"Resend {r.status_code}: {r.text}")


def _send_smtp(to: str, subject: str, html: str, text: Optional[str]) -> None:
    if not settings.smtp_host:
        raise RuntimeError("SMTP_HOST not set")
    msg = EmailMessage()
    msg["From"] = settings.mail_from
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(text or _strip_html(html))
    msg.add_alternative(html, subtype="html")
    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=15) as s:
        if settings.smtp_starttls:
            s.starttls()
        if settings.smtp_user:
            s.login(settings.smtp_user, settings.smtp_pass)
        s.send_message(msg)


def _strip_html(html: str) -> str:
    import re
    return re.sub(r"<[^>]+>", "", html)
