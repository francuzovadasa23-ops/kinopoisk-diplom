import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Настройки для тестов Кинопоиска."""

    # API
    API_BASE_URL: str = "https://api.poiskkino.dev"
    API_KEY: str = os.getenv("KINOPOISK_API_KEY", "")

    # UI
    UI_BASE_URL: str = "https://www.kinopoisk.ru"

    # Таймауты
    DEFAULT_TIMEOUT: int = 10
    PAGE_LOAD_TIMEOUT: int = 30
