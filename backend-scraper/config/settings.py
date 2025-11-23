"""
Configuration Settings - Variables d'environnement et configuration
"""

from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Configuration de l'application"""

    # Application
    APP_NAME: str = "Comparateur Prix Tech TN"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "development"  # development, staging, production

    # Database
    DATABASE_URL: str = "postgresql://comparateur:password@localhost:5432/comparateur_prix"
    DB_POOL_SIZE: int = 10
    DB_MAX_OVERFLOW: int = 20

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # Celery
    CELERY_BROKER_URL: str = "redis://localhost:6379/0"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/0"

    # Scraping
    SCRAPING_RATE_LIMIT: float = 2.0  # secondes entre requêtes
    SCRAPING_TIMEOUT: int = 30  # secondes
    SCRAPING_MAX_RETRIES: int = 3
    SCRAPING_USER_AGENT: str = "ComparateurPrixTN/1.0 (+https://votresite.tn/bot)"

    # Proxy (optionnel)
    USE_PROXY: bool = False
    PROXY_URL: Optional[str] = None

    # Storage (Cloudinary)
    CLOUDINARY_CLOUD_NAME: Optional[str] = None
    CLOUDINARY_API_KEY: Optional[str] = None
    CLOUDINARY_API_SECRET: Optional[str] = None

    # Email (Resend)
    EMAIL_FROM: str = "noreply@votresite.tn"
    RESEND_API_KEY: Optional[str] = None

    # Monitoring
    SENTRY_DSN: Optional[str] = None

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"

    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    CORS_ORIGINS: list = ["http://localhost:3000", "https://votresite.tn"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Instance globale
settings = Settings()


def get_settings() -> Settings:
    """Retourne l'instance des settings"""
    return settings
