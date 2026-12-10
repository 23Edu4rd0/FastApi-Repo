from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
    )

    API_VERSION: str = '0.2.0'
    API_BASE_URL: str = 'http://127.0.0.1:8000'
    DEBUG: bool
    CORS_ORIGINS: list[str] = ['http://localhost']

    DATABASE_URL: str
    REDIS_URL: str = 'redis://localhost:6379'

    SECRET_KEY: str
    ALGORITHM: str = 'HS256'
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    SMTP_HOST: str
    SMTP_PORT: int = 587
    SMTP_USER: str
    SMTP_PASSWORD: str
    EMAIL_FROM: str


@lru_cache
def get_settings():
    return Settings()
