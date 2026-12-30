"""Runtime settings loaded from the local environment."""

from functools import lru_cache

from pydantic import Field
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
    db_path: str = "data/jakey.db"

    primary_model: str = Field(default="deepseek-v4.1-flash", validation_alias="PRIMARY_MODEL")
    fallback_model: str = Field(
        default="minimax/minimax-m3.1-flash:free", validation_alias="FALLBACK_MODEL"
    )
    chat_model: str = Field(default="", validation_alias="CHAT_MODEL")
    task_model: str = Field(default="", validation_alias="TASK_MODEL")
    review_model: str = Field(default="", validation_alias="REVIEW_MODEL")


@lru_cache
def get_settings() -> Settings:
    """Return the cached local settings."""

    return Settings()
