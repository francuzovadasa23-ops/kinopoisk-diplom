from selenium.webdriver.common.by import By
from tests.ui.pages.base_page import BasePage


class ActorPage(BasePage):
    """Страница актёра на Кинопоиске."""

    ACTOR_NAME: tuple[str, str] = (By.XPATH, "//h1")

    def is_actor_page_loaded(self, expected_name: str) -> bool:
        """Проверяет, что заголовок страницы содержит имя актёра."""
        try:
            title_element = self.find_element(self.ACTOR_NAME, timeout=10)
            actual_name = title_element.text.strip()
            is_match = expected_name.lower() in actual_name.lower()

            if is_match:
                print(f"Страница актёра загружена: '{actual_name}'")
            else:
                print(f"Имя не совпадает. Ожидали '{expected_name}', "
                      f"получили '{actual_name}'")
            return is_match
        except Exception as e:
            print(f"Не удалось найти имя актёра: {e}")
            return False

    def is_valid_actor_url(self) -> bool:
        """Проверяет, что URL содержит '/name/'."""
        return "/name/" in self.driver.current_url
