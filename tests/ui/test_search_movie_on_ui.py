import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from allure import (description, feature, story, severity,
                    severity_level, step, title)
from tests.ui.pages.main_page import MainPage
from config.settings import Settings


SEARCH_QUERY_GENTLEMEN = Settings.SEARCH_QUERY_GENTLEMEN


@pytest.mark.ui
@feature("UI-тесты Кинопоиск")
@story("Поиск фильмов")
@severity(severity_level.CRITICAL)
class TestSearch:
    """Тесты поиска фильмов на UI Кинопоиска."""

    @title("Поиск фильма по названию на UI")
    @description(
        f"Проверяем поиск фильма "
        f"'{SEARCH_QUERY_GENTLEMEN}' через поле поиска на главной странице."
        f"Ожидаем появление выпадающего списка с подсказками "
        f"и наличие фильма '{SEARCH_QUERY_GENTLEMEN}' в списке."
    )
    def test_search_movie_on_ui(self, driver: WebDriver) -> None:
        """Тест поиска фильма по названию через UI."""
        main_page = MainPage(driver)

        with step("Открываем главную страницу Кинопоиска"):
            main_page.open_main_page()

        with step("Закрываем модальное окно через JavaScript"):
            main_page.close_modal_via_js()

        with step(f"Вводим название фильма "
                  f"'{SEARCH_QUERY_GENTLEMEN}' в поле поиска"):
            main_page.search_movie(SEARCH_QUERY_GENTLEMEN)

        with step("Проверяем появление выпадающего списка с подсказками"):
            suggestions_count = main_page.get_suggestions_count()
            assert suggestions_count > 0, ("Выпадающий список "
                                           "с подсказками не появился")
            print(f"Найдено подсказок: {suggestions_count}")

        with step("Логируем все подсказки для отладки"):
            all_suggestions = main_page.get_all_suggestions_text()
            print(f"Все подсказки: {all_suggestions}")

        with step(f"Проверяем, что фильм "
                  f"'{SEARCH_QUERY_GENTLEMEN}' есть в подсказках"):
            # Проверяем наличие в списке
            # (не позицию, т.к. первым может быть сериал)
            is_found = any(
                SEARCH_QUERY_GENTLEMEN in text for text in all_suggestions)
            assert is_found, (
                f"Фильм '{SEARCH_QUERY_GENTLEMEN}' не найден в подсказках. "
                f"Доступные подсказки: {all_suggestions}"
            )
