from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Убедитесь, что имя поля совпадает с переменной окружения
    data_base: str  # или DATABASE_URL
    yandex_client_id: str
    yandex_client_secret: str
    secret_key: str
    redirect_uri: str
    yandex_oauth_url: str
    yandex_token_url: str
    yandex_api_base_url: str



    class Config:
        env_file = ".env"  # если используете .env файл
        env_file_encoding = "utf-8"

settings = Settings()

