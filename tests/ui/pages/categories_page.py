from selenium.webdriver.common.by import By
from tests.ui.pages.base_page import BasePage


class CategoriesPage(BasePage):
    """Страница категорий фильмов."""

    URL: str = "/lists/categories/movies/1/"

    GENRE_FILTER_BUTTON: tuple[str, str] = (
        By.XPATH,
        "//a[@data-test-id='next-link' "
        "and @href='/lists/categories/movies/8/']")

    def open_categories_page(self) -> None:
        """Открывает страницу категорий."""
        self.open(self.URL)

    def click_genres_button(self) -> None:
        """Нажимает на кнопку 'Жанры' и переходит на страницу списка жанров."""
        self.click_element(self.GENRE_FILTER_BUTTON)
        print("Кликнули по кнопке 'Жанры', "
              "переходим к выбору конкретного жанра")
