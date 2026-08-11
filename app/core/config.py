"""App settings (Decision D4). JWT secret is a SecretStr with NO default, so the
container refuses to start misconfigured. Never log settings.jwt_secret.
"""
from __future__ import annotations

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Auth — no defaults on the secret: misconfig must fail loudly at startup.
    jwt_secret: SecretStr
    jwt_algorithm: str = "HS256"

    @field_validator("jwt_secret")
    @classmethod
    def _jwt_secret_must_not_be_blank(cls, v: SecretStr) -> SecretStr:
        # JWT_SECRET= (present but empty) satisfies pydantic's "required
        # field was set" check without satisfying "actually configured" —
        # an empty HS256 key would sign every token with a known secret.
        if not v.get_secret_value().strip():
            raise ValueError("JWT_SECRET is set but blank — fill it in .env")
        return v
    access_token_ttl_min: int = 60

    # Paths / data
    data_dir: str = "resources/data"
    index_dir: str = "data/index"

    # LLM (Day 2+) — reads ANTHROPIC_API_KEY from env when wired.
    llm_provider: str = "anthropic"


settings = Settings()  # raises at import if JWT_SECRET is unset — intended.
