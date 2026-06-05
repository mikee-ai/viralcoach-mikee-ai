"""SQLite-backed subscriber store. Single table, idempotent migrations."""
from __future__ import annotations

import datetime as dt
import sqlite3
from typing import Iterator, Optional

from .settings import settings


SCHEMA = """
CREATE TABLE IF NOT EXISTS subscribers (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    email       TEXT NOT NULL UNIQUE COLLATE NOCASE,
    source      TEXT,
    referrer    TEXT,
    ip_hash     TEXT,
    user_agent  TEXT,
    confirmed   INTEGER NOT NULL DEFAULT 0,
    confirmed_at TEXT,
    download_count INTEGER NOT NULL DEFAULT 0,
    unsubscribed_at TEXT,
    created_at  TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_subscribers_created ON subscribers(created_at);
CREATE INDEX IF NOT EXISTS idx_subscribers_unsub ON subscribers(unsubscribed_at);
"""

# Columns that may be missing on databases created before this version.
# Each entry: (column_name, DDL to add it). Run on every connect — cheap and idempotent.
_MIGRATIONS = [
    ("unsubscribed_at", "ALTER TABLE subscribers ADD COLUMN unsubscribed_at TEXT"),
]


def _conn() -> sqlite3.Connection:
    settings.db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(settings.db_path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    cols = {r[1] for r in conn.execute("PRAGMA table_info(subscribers)").fetchall()}
    migrated = False
    for col, ddl in _MIGRATIONS:
        if col not in cols:
            try:
                conn.execute(ddl)
                migrated = True
            except sqlite3.OperationalError:
                pass
    if migrated:
        # DDL needs an explicit commit before subsequent queries see the new column.
        conn.commit()
    return conn


def add_subscriber(
    email: str,
    *,
    source: str = "",
    referrer: str = "",
    ip_hash: str = "",
    user_agent: str = "",
    confirmed: bool = False,
) -> dict:
    """Insert (or re-subscribe if previously unsubscribed). Returns the row.

    If an existing subscriber re-submits the opt-in form, they're asking to
    come back — clear their unsubscribed_at flag."""
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    with _conn() as c:
        existing = c.execute(
            "SELECT id, unsubscribed_at FROM subscribers WHERE email = ?",
            (email.strip().lower(),),
        ).fetchone()
        if existing and existing["unsubscribed_at"]:
            c.execute(
                "UPDATE subscribers SET unsubscribed_at = NULL, "
                "confirmed = ?, confirmed_at = ? WHERE id = ?",
                (1 if confirmed else 0, now if confirmed else None, existing["id"]),
            )
        elif not existing:
            c.execute(
                """
                INSERT INTO subscribers
                  (email, source, referrer, ip_hash, user_agent, confirmed,
                   confirmed_at, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    email.strip().lower(),
                    source,
                    referrer,
                    ip_hash,
                    user_agent,
                    1 if confirmed else 0,
                    now if confirmed else None,
                    now,
                ),
            )
        row = c.execute(
            "SELECT * FROM subscribers WHERE email = ?", (email.strip().lower(),)
        ).fetchone()
    return dict(row)


def confirm(email: str) -> bool:
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    with _conn() as c:
        cur = c.execute(
            "UPDATE subscribers SET confirmed = 1, confirmed_at = ? "
            "WHERE email = ?",
            (now, email.strip().lower()),
        )
        return cur.rowcount > 0


def bump_download(email: str) -> None:
    with _conn() as c:
        c.execute(
            "UPDATE subscribers SET download_count = download_count + 1 "
            "WHERE email = ?",
            (email.strip().lower(),),
        )


def unsubscribe(email: str) -> bool:
    """Mark a subscriber as unsubscribed. Idempotent — no error if absent."""
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    with _conn() as c:
        cur = c.execute(
            "UPDATE subscribers SET unsubscribed_at = ? WHERE email = ?",
            (now, email.strip().lower()),
        )
        return cur.rowcount > 0


def get(email: str) -> Optional[dict]:
    """Get an active subscriber. Returns None if not found OR unsubscribed."""
    with _conn() as c:
        row = c.execute(
            "SELECT * FROM subscribers "
            "WHERE email = ? AND unsubscribed_at IS NULL",
            (email.strip().lower(),),
        ).fetchone()
    return dict(row) if row else None


def all_subscribers() -> Iterator[dict]:
    with _conn() as c:
        for row in c.execute(
            "SELECT * FROM subscribers ORDER BY created_at DESC"
        ):
            yield dict(row)
