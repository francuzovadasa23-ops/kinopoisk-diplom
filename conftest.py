import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config.settings import Settings
from collections.abc import Iterator


@pytest.fixture(scope="session")
def api_headers() -> dict[str, str]:
    """Возвращает заголовки для всех API-запросов."""
    return {
        "X-API-KEY": Settings.API_KEY,
        "Accept": "application/json",
    }


@pytest.fixture(scope="session")
def api_client(api_headers: dict[str, str]) -> requests.Session:
    """Создает сессию requests для API-тестов с уже встроенными заголовками."""
    session = requests.Session()
    session.headers.update(api_headers)
    session.base_url = Settings.API_BASE_URL
    return session


@pytest.fixture(scope="function")
def driver() -> Iterator[webdriver.Chrome]:
    """Создает экземпляр браузера Chrome для UI-тестов."""
    chrome_options = Options()
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-notifications")

    browser: webdriver.Chrome = webdriver.Chrome(options=chrome_options)

    browser.implicitly_wait(5)
    browser.set_page_load_timeout(Settings.PAGE_LOAD_TIMEOUT)

    yield browser
    browser.quit()
