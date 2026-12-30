"""Runtime settings loaded from the local environment."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Local service settings.

    All values can be overridden with ``JAKEY_*`` environment variables or a
    local ``.env`` file. Secrets for other services are read by those services,
    not by the API process.
    """

    model_config = SettingsConfigDict(env_file=".env", env_prefix="JAKEY_", extra="ignore")

    host: str = "127.0.0.1"
    port: int = 8787
    env: str = "local"
    log_level: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    """Return the cached local settings."""

    return Settings()
