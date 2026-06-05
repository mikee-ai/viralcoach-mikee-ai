"""HMAC-signed, time-limited tokens for download/confirmation links.

Format: <payload_b64>.<sig_b64>
Payload: {"email": "...", "kind": "download"|"confirm", "exp": <unix>}
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import time
from typing import Literal, Optional

from .settings import settings


Kind = Literal["download", "confirm"]


def _b64u(b: bytes) -> str:
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")


def _b64u_decode(s: str) -> bytes:
    pad = "=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s + pad)


def make(email: str, kind: Kind, ttl: Optional[int] = None) -> str:
    if ttl is None:
        ttl = settings.download_token_ttl
    payload = {
        "email": email.strip().lower(),
        "kind": kind,
        "exp": int(time.time()) + int(ttl),
    }
    body = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    sig = hmac.new(
        settings.token_secret.encode("utf-8"), body, hashlib.sha256
    ).digest()
    return f"{_b64u(body)}.{_b64u(sig)}"


def parse(token: str, *, expected_kind: Kind) -> Optional[str]:
    """Return the email if the token is valid + correct kind + not expired. Else None."""
    try:
        body_b64, sig_b64 = token.split(".", 1)
        body = _b64u_decode(body_b64)
        sig = _b64u_decode(sig_b64)
    except Exception:
        return None
    expected_sig = hmac.new(
        settings.token_secret.encode("utf-8"), body, hashlib.sha256
    ).digest()
    if not hmac.compare_digest(sig, expected_sig):
        return None
    try:
        payload = json.loads(body)
    except Exception:
        return None
    if payload.get("kind") != expected_kind:
        return None
    if int(payload.get("exp", 0)) < int(time.time()):
        return None
    email = payload.get("email")
    if not isinstance(email, str):
        return None
    return email
