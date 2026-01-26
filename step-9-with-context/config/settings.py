"""Step 9: Application settings with ETL and MCP configuration."""

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Server Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_reload: bool = True

    # ETL Configuration
    etl_chunk_size: int = 10000
    etl_max_file_size_mb: int = 100
    upload_dir: str = "./uploads"
    processed_dir: str = "./processed"

    # MCP Server Configuration
    mcp_server_host: str = "localhost"
    mcp_server_port: int = 8001

    # Logging
    log_level: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()

