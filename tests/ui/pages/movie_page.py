from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from tests.ui.pages.base_page import BasePage


class MoviePage(BasePage):
    """Страница карточки фильма или сериала на Кинопоиске."""

    MOVIE_TITLE: tuple[str, str] = (By.XPATH, "//h1")
    ACTOR_LINKS: tuple[str, str] = (By.CSS_SELECTOR, "a[itemprop='actor']")

    def is_movie_page_loaded(self, expected_title_part: str) -> bool:
        """
        Проверяет, что страница фильма загрузилась
        и заголовок содержит ожидаемое слово.
        """
        try:
            title_element = self.find_element(self.MOVIE_TITLE, timeout=10)
            actual_title = title_element.text.strip()
            is_match = expected_title_part.lower() in actual_title.lower()

            if is_match:
                print(f"Заголовок страницы совпадает: '{actual_title}'")
            else:
                print(f"Заголовок не совпадает. "
                      f"Ожидали '{expected_title_part}', "
                      f"получили '{actual_title}'")
            return is_match
        except Exception as e:
            print(f"Не удалось найти заголовок фильма: {e}")
            return False

    def is_valid_film_url(self) -> bool:
        """Проверяет, что URL содержит '/film/' или '/series/'."""
        current_url = self.driver.current_url.lower()
        return "/film/" in current_url or "/series/" in current_url

    def get_first_actor_name(self) -> str:
        """Возвращает имя первого актёра в списке."""
        try:
            actors = self.find_elements(self.ACTOR_LINKS, timeout=10)
            if actors:
                actor_name = actors[0].text.strip()
                print(f"Первый актёр: '{actor_name}'")
                return actor_name
            return ""
        except Exception as e:
            print(f"Не удалось найти актёров: {e}")
            return ""

    def click_first_actor(self) -> None:
        """Кликает по первому актёру и ждёт перехода на его страницу."""
        actors = self.find_elements(self.ACTOR_LINKS, timeout=10)
        if not actors:
            raise Exception("Список актёров пуст")

        first_actor = actors[0]
        original_url = self.driver.current_url

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            first_actor)
        first_actor.click()
        print("Кликнули по первому актёру")

        WebDriverWait(self.driver, 10).until(
            lambda driver: driver.current_url != original_url
        )
        print(f"URL страницы актёра: {self.driver.current_url}")
