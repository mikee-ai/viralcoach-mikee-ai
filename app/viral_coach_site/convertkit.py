"""Optional ConvertKit forward-on-subscribe. Best-effort, never blocks the response."""
from __future__ import annotations

import httpx

from .settings import settings


async def maybe_forward(email: str) -> None:
    if not (settings.convertkit_api_key and settings.convertkit_form_id):
        return
    url = (
        f"https://api.convertkit.com/v3/forms/"
        f"{settings.convertkit_form_id}/subscribe"
    )
    try:
        async with httpx.AsyncClient(timeout=10) as c:
            await c.post(url, json={"api_key": settings.convertkit_api_key, "email": email})
    except Exception:
        pass  # never block on ESP failures
