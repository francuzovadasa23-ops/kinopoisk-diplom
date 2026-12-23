import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from allure import (description, feature, story, severity,
                    severity_level, step, title)
from tests.ui.pages.main_page import MainPage
from tests.ui.pages.movie_page import MoviePage


@pytest.mark.ui
@feature("UI-тесты Кинопоиск")
@story("Навигация по карточкам фильмов")
@severity(severity_level.CRITICAL)
class TestMovieCardNavigation:
    """Тесты перехода к карточке фильма или сериала."""

    @title("Переход к карточке через клик по постеру на главной")
    @description(
        "На главной странице кликаем по первой карточке "
        "и проверяем, что открылась страница с правильным названием."
    )
    def test_open_movie_from_main_page(self, driver: WebDriver) -> None:
        """Тест перехода к карточке через клик по постеру на главной."""

        main_page = MainPage(driver)
        movie_page = MoviePage(driver)

        with step("Открываем главную страницу Кинопоиска"):
            main_page.open_main_page()

        with step("Закрываем модальное окно через JavaScript"):
            main_page.close_modal_via_js()

        with step("Получаем название первой карточки на главной"):
            expected_title = main_page.get_first_movie_title_from_main()
            assert expected_title, ("Не удалось получить название "
                                    "первой карточки на главной")

        with step("Кликаем по первой карточке"):
            main_page.click_first_movie_poster()

        with step("Проверяем, что URL изменился "
                  "на страницу фильма или сериала"):
            is_valid_url = movie_page.is_valid_film_url()
            assert is_valid_url, (
                f"URL не содержит '/film/' или '/series/'. "
                f"Текущий URL: {driver.current_url}"
            )
            print(f"URL страницы: {driver.current_url}")

        with step("Проверяем, что заголовок на странице "
                  "соответствует ожидаемому"):
            is_title_correct = movie_page.is_movie_page_loaded(expected_title)
            assert is_title_correct, (
                f"Заголовок страницы не содержит '{expected_title}'"
            )
