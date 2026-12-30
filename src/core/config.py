"""Application configuration loaded from environment variables / .env."""

from functools import lru_cache
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

from src.core.constants import EMBEDDING_DIMENSIONS


class Settings(BaseSettings):
    """Typed runtime settings (equivalent of validated process.env via zod)."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: Literal["local", "test", "prod"] = "local"
    log_level: str = "INFO"

    # Required — fail fast on startup if DATABASE_URL is missing.
    database_url: str

    openai_api_key: SecretStr = SecretStr("")
    cohere_api_key: SecretStr = SecretStr("")

    embedding_model: str = "text-embedding-3-small"
    embedding_dimensions: int = EMBEDDING_DIMENSIONS
    llm_model: str = ""
    judge_model: str = ""
    use_rerank: bool = False

    demo_token: SecretStr = SecretStr("")
    max_upload_mb: int = 10
    max_pdf_pages: int = 50
    rate_limit_qa: str = "20/minute"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached settings instance."""
    return Settings()  # type: ignore[call-arg]  # populated from env / .env by pydantic-settings
