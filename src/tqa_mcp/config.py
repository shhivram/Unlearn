from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Only read variables starting with TQA_, also read the .env file
    model_config = SettingsConfigDict(env_prefix="TQA_", env_file=".env", extra="ignore")

    transport: Literal["stdio", "http"] = "http"   # only these two values allowed
    http_port: int = 8080                          # must be a number
    postgres_dsn: str = "postgresql://tqa:tqa@localhost:5432/tqa"
    redis_url: str = "redis://localhost:6379/0"
    policy_default_deny: bool = True
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
