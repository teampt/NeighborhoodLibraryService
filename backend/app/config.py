from pydantic_settings import BaseSettings
from typing import Optional
from functools import lru_cache

class Settings(BaseSettings):
    APP_NAME: str = "Library Management System"
    VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "production"

    DATABASE_URL: str = "postgresql://postgres:password@localhost:5432/library_db"
    DB_POOL_SIZE: int = 5
    DB_MAX_OVERFLOW: int = 10
    DB_POOL_TIMEOUT: int = 30
    DB_POOL_RECYCLE: int = 3600
    DB_ECHO: bool = False

    DEFAULT_LOAN_DAYS: int = 14
    MAX_BOOKS_PER_MEMBER: int = 5
    MAX_RENEWALS: int = 2
    FINE_PER_DAY: float = 1.0
    MAX_FINE_AMOUNT: float = 100.0
    GRACE_PERIOD_DAYS: int = 1

    RATE_LIMIT_ENABLED: bool = True
    RATE_LIMIT_PER_MINUTE: int = 60

    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"
    LOG_ROTATION: str = "100 MB"
    LOG_RETENTION: str = "30 days"

    # CORS_ORIGINS: list[str] = ["http://localhost:3000"]
    # CORS_CREDENTIALS: bool = True
    # CORS_METHODS: list[str] = ["*"]
    # CORS_HEADERS: list[str] = ["*"]

    DEFAULT_PAGE_SIZE: int = 20
    MAX_PAGE_SIZE: int = 100

    class Config:
        env_file = ".env"
        case_sensitive = True

@lru_cache()
def get_settings() -> Settings:
    return Settings()

settings = get_settings()
