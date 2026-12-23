from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from tests.ui.pages.base_page import BasePage
from config.settings import Settings


SEARCH_QUERY_GENTLEMEN = Settings.SEARCH_QUERY_GENTLEMEN


class MainPage(BasePage):
    """Главная страница Кинопоиска."""

    URL: str = "/"

    SEARCH_INPUT: tuple[str, str] = (
        By.CSS_SELECTOR, "input.kinopoisk-header-search-form-input__input")
    SEARCH_SUGGESTIONS: tuple[str, str] = (
        By.CSS_SELECTOR,
        "#suggest-container .suggest-item, #suggest-container li")
    MOVIE_GENTLEMEN: tuple[str, str] = (By.ID, "suggest-item-film-1143242")

    def open_main_page(self) -> None:
        """Открывает главную страницу."""
        self.open(self.URL)

    def search_movie(self, query: str) -> None:
        """Вводит запрос в поле поиска."""
        search_field: WebElement = self.find_element(self.SEARCH_INPUT)
        search_field.clear()
        search_field.send_keys(query)

    def get_suggestions_count(self) -> int:
        """Возвращает количество подсказок в выпадающем списке."""
        suggestions = self.find_elements(self.SEARCH_SUGGESTIONS)
        return len(suggestions)

    def get_all_suggestions_text(self) -> list[str]:
        """Возвращает текст всех подсказок в выпадающем списке."""
        suggestions: list[WebElement] = self.find_elements(
            self.SEARCH_SUGGESTIONS)
        return [s.text for s in suggestions]

    def is_specific_movie_visible(self) -> bool:
        f"""Проверяет, виден ли конкретный фильм '{SEARCH_QUERY_GENTLEMEN}'"""
        try:
            element = self.find_element(self.MOVIE_GENTLEMEN, timeout=3)
            return element.is_displayed()
        except (NoSuchElementException, TimeoutException):
            return False

    def get_specific_movie_text(self) -> str:
        f"""Возвращает текст конкретного фильма '{SEARCH_QUERY_GENTLEMEN}'."""
        element = self.find_element(self.MOVIE_GENTLEMEN)
        return element.text

    def get_first_movie_title_from_main(self) -> str:
        """
        Получает название первой карточки (фильма или сериала)
        на главной странице.
        """
        title_locator = (
            By.XPATH, "//a[@data-test-id='next-link']//span["
                      "contains(@style, '-webkit-line-clamp')]//span")

        try:
            first_title_element = self.find_element(title_locator, timeout=10)
            movie_title = first_title_element.text.strip()
            print(f"Первая карточка на главной: '{movie_title}'")
            return movie_title
        except Exception as e:
            print(f"Не удалось найти название первой карточки: {e}")
            return ""

    def click_first_movie_poster(self) -> None:
        """Кликает по первой карточке фильма
        и ждет перехода на страницу фильма/сериала."""
        from selenium.webdriver.support.ui import WebDriverWait

        poster_link_locator = (
            By.XPATH,
            "(//a[@data-test-id='next-link' and ("
            "contains(@href, '/film/') or contains(@href, '/series/'))])[1]"
        )

        try:
            first_link = self.find_element(poster_link_locator, timeout=10)

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", first_link)
            self.driver.execute_script("arguments[0].click();", first_link)
            print("Клик выполнен")

            WebDriverWait(self.driver, 10).until(
                lambda driver: "/film/" in driver.current_url
                               or "/series/" in driver.current_url
            )
            print(f"Переход выполнен. Новый URL: {self.driver.current_url}")

        except Exception as e:
            print(f"Ошибка при клике или ожидании перехода: {e}")
            raise
