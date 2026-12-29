"""All settings live here. No other file reads os.environ."""
from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="TQA_",     # only read variables starting with TQA_
        env_file=".env",       # also read the .env file
        extra="ignore",        # ignore unrelated variables
    )

    transport: Literal["stdio", "http"] = "http"
    http_port: int = 8080
    stateless_http: bool = True
    public_key_path: str = "keys/public.pem"
    token_audience: str = "tqa-mcp"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    postgres_dsn: str = "postgresql://tqa_app:tqa_app@localhost:5433/tqa"
    redis_url: str = "redis://localhost:6379/0"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Read settings once; every file gets the same copy."""
    return Settings()