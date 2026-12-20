from __future__ import annotations

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str | None = None

    class Config:
        env_file = ".env"
        extra = "allow"


settings = Settings()
