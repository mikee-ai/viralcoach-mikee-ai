"""Drip email sequence sender.

Runs on a background loop inside the FastAPI app. Every 5 minutes, checks for
subscribers who are due their next sequence email and sends it.

Sequence: 5 emails, 1 per day, starting 1 day after opt-in.
"""
from __future__ import annotations

import asyncio
import datetime as dt
import logging
import sqlite3
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from . import emailer
from .settings import settings

logger = logging.getLogger("drip")

TEMPLATES_DIR = Path(__file__).parent.parent / "templates"

_env = Environment(
    loader=FileSystemLoader(str(TEMPLATES_DIR)),
    autoescape=select_autoescape(["html", "xml"]),
)

# Sequence definition: (day_offset_from_signup, template_file, subject_line)
SEQUENCE = [
    (1, "sequence/day-1-hooks.html.j2",     "I filmed 47 videos last month. 39 of them flopped."),
    (2, "sequence/day-2-funnel.html.j2",     "The week I almost deleted my entire account"),
    (3, "sequence/day-3-brevity.html.j2",    "The 3am moment that changed how I make content forever"),
    (4, "sequence/day-4-reposts.html.j2",    "I got my Sundays back"),
    (5, "sequence/day-5-the-agent.html.j2",  "The math on waiting (it's worse than you think)"),
]


# ---------- DB helpers (separate table for drip state) ----------

_DRIP_SCHEMA = """
CREATE TABLE IF NOT EXISTS drip_log (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    email       TEXT NOT NULL,
    day_num     INTEGER NOT NULL,
    sent_at     TEXT NOT NULL,
    UNIQUE(email, day_num)
);
CREATE INDEX IF NOT EXISTS idx_drip_email ON drip_log(email);
"""


def _conn() -> sqlite3.Connection:
    settings.db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(settings.db_path)
    conn.row_factory = sqlite3.Row
    conn.executescript(_DRIP_SCHEMA)
    return conn


def _public_url(path: str) -> str:
    return settings.public_base_url.rstrip("/") + path


def _get_pending() -> list[dict]:
    """Find subscribers due for their next drip email.

    Logic: for each active (confirmed, not unsubscribed) subscriber,
    find the highest day_num already sent (0 if none). If the next day_num
    in the sequence has elapsed (signup + day_offset <= now), it's due.
    """
    now = dt.datetime.now(dt.timezone.utc)
    results = []

    with _conn() as c:
        # Get all active subscribers
        rows = c.execute(
            "SELECT email, created_at FROM subscribers "
            "WHERE confirmed = 1 AND unsubscribed_at IS NULL"
        ).fetchall()

        for row in rows:
            email = row["email"]
            created_str = row["created_at"]
            try:
                created = dt.datetime.fromisoformat(created_str)
                if created.tzinfo is None:
                    created = created.replace(tzinfo=dt.timezone.utc)
            except (ValueError, TypeError):
                continue

            # What's the last day sent?
            last = c.execute(
                "SELECT MAX(day_num) as last_day FROM drip_log WHERE email = ?",
                (email,),
            ).fetchone()
            last_day = last["last_day"] or 0

            # Check next email in sequence
            for day_offset, template, subject in SEQUENCE:
                if day_offset <= last_day:
                    continue
                # Is it time?
                due_at = created + dt.timedelta(days=day_offset)
                if now >= due_at:
                    results.append({
                        "email": email,
                        "day_num": day_offset,
                        "template": template,
                        "subject": subject,
                    })
                break  # Only queue the NEXT one, not all at once

    return results


def _send_drip(email: str, day_num: int, template: str, subject: str) -> bool:
    """Send one drip email and log it. Returns True on success."""
    try:
        html = _env.get_template(template).render(
            email=email,
            base_url=settings.public_base_url,
            unsubscribe_url=_public_url(f"/unsubscribe?email={email}"),
        )
        emailer.send(to=email, subject=subject, html=html)

        with _conn() as c:
            now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
            c.execute(
                "INSERT OR IGNORE INTO drip_log (email, day_num, sent_at) "
                "VALUES (?, ?, ?)",
                (email, day_num, now),
            )
        logger.info("Drip day-%d sent to %s", day_num, email)
        return True
    except Exception:
        logger.exception("Failed to send drip day-%d to %s", day_num, email)
        return False


def run_drip_cycle() -> int:
    """Check for pending drip emails and send them. Returns count sent."""
    pending = _get_pending()
    sent = 0
    for item in pending:
        if _send_drip(item["email"], item["day_num"], item["template"], item["subject"]):
            sent += 1
    return sent


# ---------- Background loop ----------

async def drip_loop(interval: int = 300):
    """Run the drip check every `interval` seconds (default 5 min)."""
    logger.info("Drip loop started (interval=%ds)", interval)
    while True:
        try:
            sent = await asyncio.get_event_loop().run_in_executor(None, run_drip_cycle)
            if sent:
                logger.info("Drip cycle: sent %d emails", sent)
        except Exception:
            logger.exception("Drip cycle error")
        await asyncio.sleep(interval)
