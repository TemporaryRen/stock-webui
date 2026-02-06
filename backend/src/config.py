"""Application configuration management."""

from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.

    Attributes:
        PROJECT_NAME: Application name for documentation.
        APP_VERSION: Application version.
        DEBUG: Debug mode flag.
        HOST: Server host address.
        PORT: Server port number.
        RELOAD: Auto-reload on code changes.
        DATABASE_URL: SQLite database connection string.
        DATABASE_POOL_SIZE: Database connection pool size.
        DATABASE_ECHO: Log SQL queries flag.
        CORS_ORIGINS: CORS allowed origins list.
        LOG_LEVEL: Logging level.
        LOG_FORMAT: Logging format (json or pretty).
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # Application
    APP_NAME: str = "Stock Trading API"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = False

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    RELOAD: bool = False

    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./data/trading.db"
    DATABASE_POOL_SIZE: int = 5
    DATABASE_ECHO: bool = False

    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:5173"]

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "json"


settings = Settings()
