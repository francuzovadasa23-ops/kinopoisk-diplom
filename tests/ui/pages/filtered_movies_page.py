from selenium.webdriver.common.by import By
from tests.ui.pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FilteredMoviesPage(BasePage):
    """Страница со списком фильмов,
    отфильтрованных по жанру и другим параметрам."""

    PAGE_HEADING: tuple[str, str] = (By.TAG_NAME, "h1")
    MOVIE_TITLES: tuple[str, str] = (
        By.CSS_SELECTOR,
        "a[data-test-id='next-link'] [class*='mainTitle'] span")
    YEAR_FILTER_BUTTON: tuple[str, str] = (
        By.CSS_SELECTOR, "button[aria-label='Годы']")
    COUNTRY_FILTER_BUTTON: tuple[str, str] = (
        By.CSS_SELECTOR, "button[aria-label='Страны']")

    def is_genre_page_loaded(self, genre_name: str) -> bool:
        """Проверяет, что заголовок страницы содержит название жанра."""
        try:
            wait = WebDriverWait(self.driver, 15)
            heading = wait.until(EC.visibility_of_element_located(
                self.PAGE_HEADING))
            return genre_name in heading.text
        except Exception as e:
            print(f"Ошибка при поиске заголовка: {e}")
            return False

    def get_first_movie_titles(self) -> list[str]:
        """Возвращает названия первых 5 фильмов на странице."""
        elements = self.find_elements(self.MOVIE_TITLES, timeout=10)
        return [el.text.strip() for el in elements[:5] if el.text.strip()]

    def get_movies_count(self) -> int:
        """Возвращает количество фильмов на странице."""
        elements = self.find_elements(self.MOVIE_TITLES, timeout=10)
        return len(elements)

    def select_year(self, year: str) -> None:
        """Открывает фильтр 'Годы' и выбирает нужный год."""
        year_button = self.find_element(self.YEAR_FILTER_BUTTON, timeout=10)
        self.driver.execute_script("arguments[0].click();", year_button)
        print("Открыт фильтр 'Год'")

        year_option = (
            By.XPATH, f"//*[@role='option' or contains("
                      f"@class, 'item')][contains(., '{year}')]")
        option = self.find_element(year_option, timeout=5)
        self.driver.execute_script("arguments[0].click();", option)
        print(f"Выбран год: {year}")

    def select_country(self, country: str) -> None:
        """Открывает фильтр 'Страны' и выбирает нужную страну."""
        country_button = self.find_element(
            self.COUNTRY_FILTER_BUTTON, timeout=10)
        self.driver.execute_script("arguments[0].click();", country_button)
        print("Открыт фильтр 'Страна'")

        country_option = (
            By.XPATH, f"//*[@role='option' or contains("
                      f"@class, 'item')][contains(., '{country}')]")
        option = self.find_element(country_option, timeout=5)
        self.driver.execute_script("arguments[0].click();", option)
        print(f"Выбрана страна: {country}")
