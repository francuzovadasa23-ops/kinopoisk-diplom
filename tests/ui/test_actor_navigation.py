import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from allure import (description, feature, story, severity,
                    severity_level, step, title)
from tests.ui.pages.movie_page import MoviePage
from tests.ui.pages.actor_page import ActorPage
from config.settings import Settings


SEARCH_QUERY_GENTLEMEN = Settings.SEARCH_QUERY_GENTLEMEN
MOVIE_ID_GENTLEMEN = Settings.MOVIE_ID_GENTLEMEN
MOVIE_URL_GENTLEMEN = Settings.MOVIE_URL_GENTLEMEN


@pytest.mark.ui
@feature("UI-тесты Кинопоиск")
@story("Переход к странице актёра")
@severity(severity_level.NORMAL)
class TestActorNavigation:
    """Тесты перехода к странице актёра с карточки фильма."""

    @title(f"Переход к странице актёра через клик ("
           f"фильм '{SEARCH_QUERY_GENTLEMEN}')")
    @description(
        f"На странице фильма "
        f"'{SEARCH_QUERY_GENTLEMEN}' кликаем по первому актёру "
        f"и проверяем, что открылась страница актёра с правильным именем. "
    )
    def test_actor_navigation(self, driver: WebDriver) -> None:
        """Тест перехода к странице актёра."""
        movie_page = MoviePage(driver)
        actor_page = ActorPage(driver)

        with step(f"Открываем карточку фильма "
                  f"'{SEARCH_QUERY_GENTLEMEN}' (ID {MOVIE_ID_GENTLEMEN})"):
            driver.get(MOVIE_URL_GENTLEMEN)

        with step("Закрываем модальное окно через JavaScript"):
            movie_page.close_modal_via_js()

        with step(f"Проверяем, что открылась страница фильма "
                  f"'{SEARCH_QUERY_GENTLEMEN}'"):
            is_loaded = movie_page.is_movie_page_loaded(SEARCH_QUERY_GENTLEMEN)
            assert is_loaded, (f"Не удалось загрузить страницу фильма "
                               f"'{SEARCH_QUERY_GENTLEMEN}'")

        with step("Получаем имя первого актёра"):
            actor_name = movie_page.get_first_actor_name()
            assert actor_name, (f"Не удалось найти актёров на странице фильма "
                                f"'{SEARCH_QUERY_GENTLEMEN}'")

        with step("Кликаем по первому актёру"):
            movie_page.click_first_actor()

        with step("Проверяем, что URL изменился на страницу актёра"):
            is_valid_url = actor_page.is_valid_actor_url()
            assert is_valid_url, (
                f"URL не содержит '/name/'. Текущий URL: {driver.current_url}"
            )

        with step("Проверяем, что имя актёра в заголовке страницы совпадает"):
            is_name_correct = actor_page.is_actor_page_loaded(actor_name)
            assert is_name_correct, (
                f"Имя актёра в заголовке не совпадает "
                f"с ожидаемым '{actor_name}'"
            )
