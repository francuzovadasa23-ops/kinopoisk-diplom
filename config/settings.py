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

    # --- Тестовые данные (UI и API) ---
    MOVIE_ID_GENTLEMEN: str = "1143242"
    MOVIE_URL_GENTLEMEN: str = f"{UI_BASE_URL}/film/{MOVIE_ID_GENTLEMEN}/"
    SEARCH_QUERY_GENTLEMEN: str = "Джентльмены"

    GENRE_DRAMA_URL: str = f"{UI_BASE_URL}/lists/movies/genre--drama/"
    GENRE_DRAMA: str = "Драмы"
    YEAR_2021: str = "2021"
    COUNTRY_RUSSIA: str = "Россия"

    # --- Параметры для API-тестов ---
    GENRE_CRIMINAL: str = "криминал"
    YEARS_RANGE_2019_2020: str = "2019-2020"
    SORT_FIELD_RATING: str = "rating.kp"
    SORT_TYPE_DESC: int = 1
    FILTER_LIMIT: int = 5

    # --- Негативные тестовые данные ---
    INVALID_RATING_KP: str = "10.1"
    NON_EXISTENT_MOVIE_ID: str = "88888"
