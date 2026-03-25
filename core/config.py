from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    app_name: str = "My Cool API"
    debug: bool = True
    currency_api_url: str = "https://api.exchangerate-api.com/v4/latest/USD"
    database_url: str = "sqlite:///./test.db"

    class Config:
        env_file = ".env"


@lru_cache
def get_settings():
    return Settings()


settings = get_settings()