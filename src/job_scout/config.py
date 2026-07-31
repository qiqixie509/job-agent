from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path
from functools import lru_cache

from pydantic import Field, SecretStr



_REPO_ENV=Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    """Runtime configuration, read once from the environement or ``.env``."""
    model_config = SettingsConfigDict(
        env_file=(_REPO_ENV, ".env"),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    scout_model: str = Field(default="openai:gpt-4o-mini", alias="SCOUT_MODEL")

    open_api_key: SecretStr = Field(default=SecretStr(""), alias="OPEN_API_KEY")

    opik_api_key: SecretStr = Field(default=SecretStr(""), alias="OPIK_API_KEY")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the process-wide settings singleton."""
    return Settings()