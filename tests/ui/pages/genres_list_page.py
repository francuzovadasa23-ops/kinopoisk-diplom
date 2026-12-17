from selenium.webdriver.common.by import By
from tests.ui.pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait


class GenresListPage(BasePage):
    """Страница со списком всех жанров."""

    def select_genre(self, genre_name: str) -> None:
        """Выбирает жанр из списка и ждёт загрузки новой страницы."""
        genre_locator = (
            By.XPATH, "//a[@data-test-id='next-link' "
                      "and @href='/lists/movies/genre--drama/?b=top']")
        self.click_element(genre_locator)
        genre_element = self.find_element(genre_locator)
        genre_element.click()
        print(f"Выбран жанр: {genre_name}")

        WebDriverWait(self.driver, 10).until(
            lambda driver: "genre--" in driver.current_url.lower()
        )
        print(f"Перешли на страницу: {self.driver.current_url}")
