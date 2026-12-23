from typing import Any
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.settings import Settings


class BasePage:
    """Базовый класс для всех страниц с методами ожидания."""

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.base_url = Settings.UI_BASE_URL
        self.timeout = Settings.DEFAULT_TIMEOUT

    def open(self, path: str) -> None:
        """Открывает страницу по относительному пути."""
        self.driver.get(f"{self.base_url}{path}")

    def close_modal_via_js(self) -> None:
        """Закрывает модальные окна ReactModalPortal через JavaScript."""
        self.driver.execute_script("""
            // Удаляем ReactModalPortal
            document.querySelectorAll('[class*="ReactModalPortal"]')
                .forEach(el => el.remove());

            // Сбрасываем блокировку скролла
            document.body.style.overflow = 'auto';
            document.documentElement.style.overflow = 'auto';
        """)
        print("Модальное окно удалено через JavaScript")

    def find_element(
            self, locator: tuple[str, str], timeout: int | None = None) -> Any:
        """Явное ожидание появления элемента на странице."""
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        return wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator: tuple[str, str],
                      timeout: int | None = None) -> list:
        """Явное ожидание появления списка элементов."""
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        return wait.until(EC.presence_of_all_elements_located(locator))

    def click_element(self, locator: tuple[str, str]) -> None:
        """Клик по элементу с ожиданием его кликабельности."""
        wait = WebDriverWait(self.driver, self.timeout)
        element = wait.until(EC.element_to_be_clickable(locator))
        element.click()
