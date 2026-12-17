from selenium.webdriver.remote.webdriver import WebDriver
from allure import description, feature, severity, severity_level, step, title
from tests.ui.pages.main_page import MainPage


@feature("UI: Поиск фильмов")
@severity(severity_level.CRITICAL)
class TestSearch:
    """Тесты поиска фильмов на UI Кинопоиска."""

    @title("Поиск фильма по названию на UI")
    @description(
        "Проверяем поиск фильма 'Джентльмены' через поле поиска на главной странице."
        "Ожидаем появление выпадающего списка с подсказками "
        "и наличие фильма 'Джентльмены' в списке."
    )
    def test_search_movie_on_ui(self, driver: WebDriver) -> None:
        """Тест поиска фильма по названию через UI."""
        main_page = MainPage(driver)

        with step("Открываем главную страницу Кинопоиска"):
            main_page.open_main_page()

        with step("Закрываем модальное окно через JavaScript"):
            main_page.close_modal_via_js()

        with step("Вводим название фильма 'Джентльмены' в поле поиска"):
            main_page.search_movie("Джентльмены")

        with step("Проверяем появление выпадающего списка с подсказками"):
            suggestions_count = main_page.get_suggestions_count()
            assert suggestions_count > 0, "Выпадающий список с подсказками не появился"
            print(f"Найдено подсказок: {suggestions_count}")

        with step("Логируем все подсказки для отладки"):
            all_suggestions = main_page.get_all_suggestions_text()
            print(f"Все подсказки: {all_suggestions}")

        with step("Проверяем, что фильм 'Джентльмены' есть в подсказках"):
            # Проверяем наличие в списке (не позицию, т.к. первым может быть сериал)
            is_found = any("Джентльмены" in text for text in all_suggestions)
            assert is_found, (
                f"Фильм 'Джентльмены' не найден в подсказках. "
                f"Доступные подсказки: {all_suggestions}"
            )
