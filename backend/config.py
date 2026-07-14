from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Настройки приложения.

    Значения читаются из переменных окружения (или файла `.env`).
    Имена полей нечувствительны к регистру: `DATA_BASE` -> `data_base`.
    """

    # --- База данных ---
    # Пример: postgresql+asyncpg://user:password@localhost:5432/crud
    data_base: str

    # --- Безопасность ---
    # Секрет для подписи JWT. Сгенерировать: `openssl rand -hex 32`
    secret_key: str

    # --- Yandex OAuth ---
    yandex_client_id: str
    yandex_client_secret: str
    # Должен совпадать с Redirect URI, указанным в настройках приложения Яндекс.
    redirect_uri: str

    # Эндпоинты Яндекса. Значения по умолчанию менять обычно не нужно.
    yandex_oauth_url: str = "https://oauth.yandex.ru/authorize"
    yandex_token_url: str = "https://oauth.yandex.ru/token"
    yandex_api_base_url: str = "https://login.yandex.ru/info"

    # --- Cookie / фронтенд ---
    # Куда редиректить после успешного входа (SPA-маршрут).
    login_redirect_url: str = "/dashboard"
    # Ставить ли флаг Secure на cookie сессии (включать за HTTPS в проде).
    cookie_secure: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


settings = Settings()
