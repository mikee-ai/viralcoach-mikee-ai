"""Run with `python -m viral_coach_site` or `viral-coach-site`."""
import uvicorn

from .settings import settings


def main() -> None:
    uvicorn.run(
        "viral_coach_site.app:app",
        host=settings.host,
        port=settings.port,
        log_level="info",
        access_log=True,
        proxy_headers=True,
        forwarded_allow_ips="*",
    )


if __name__ == "__main__":
    main()
