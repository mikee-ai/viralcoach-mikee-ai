"""Typed settings from .env / environment."""
from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    public_base_url: str = "http://localhost:8088"
    host: str = "127.0.0.1"
    port: int = 8088

    db_path: Path = Path("./viral-coach-site.db")
    bundle_path: Path = Path("./bundle/viral-coach-starter.zip")

    mailer: Literal["resend", "smtp", "console"] = "console"
    resend_api_key: str = ""
    mail_from: str = "Viral Coach Agent <hi@example.com>"

    smtp_host: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_pass: str = ""
    smtp_starttls: bool = True

    require_confirmation: bool = False
    download_token_ttl: int = 1209600
    token_secret: str = "change-me"

    convertkit_api_key: str = ""
    convertkit_form_id: str = ""


settings = Settings()
