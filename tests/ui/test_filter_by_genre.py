import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from allure import (description, feature, story, severity,
                    severity_level, step, title)
from tests.ui.pages.categories_page import CategoriesPage
from tests.ui.pages.genres_list_page import GenresListPage
from tests.ui.pages.filtered_movies_page import FilteredMoviesPage
from config.settings import Settings


GENRE_DRAMA = Settings.GENRE_DRAMA


@pytest.mark.ui
@feature("UI-тесты Кинопоиск")
@story("Фильтрация по жанру")
@severity(severity_level.CRITICAL)
class TestFilterByGenre:
    """Тесты фильтрации фильмов по жанру на UI Кинопоиска."""

    @title(f"Фильтрация фильмов по жанру '{GENRE_DRAMA}'")
    @description(
        f"Проверяем полный сценарий выбора жанра: "
        f"переход в категории -> кнопка 'Жанры' -> выбор '{GENRE_DRAMA}' "
        f"-> проверка списка фильмов. "
    )
    def test_filter_by_genre(self, driver: WebDriver) -> None:
        """Тест фильтрации фильмов по жанру."""

        categories_page = CategoriesPage(driver)
        genres_list_page = GenresListPage(driver)
        filtered_page = FilteredMoviesPage(driver)

        with step("Открываем страницу категорий фильмов"):
            categories_page.open_categories_page()

        with step("Закрываем модальное окно через JavaScript"):
            categories_page.close_modal_via_js()

        with step("Нажимаем на кнопку 'Жанры'"):
            categories_page.click_genres_button()

        with step(f"Выбираем жанр '{GENRE_DRAMA}' из списка"):
            genres_list_page.select_genre(GENRE_DRAMA)

        with step(f"Проверяем, что загрузилась страница с жанром "
                  f"'{GENRE_DRAMA}'"):
            is_loaded = filtered_page.is_genre_page_loaded(GENRE_DRAMA)
            assert is_loaded, f"Заголовок страницы не содержит '{GENRE_DRAMA}'"
            print(f"URL страницы: {driver.current_url}")

        with step("Проверяем, что на странице отображаются фильмы"):
            movie_titles = filtered_page.get_first_movie_titles()
            assert len(movie_titles) > 0, ("Список фильмов пуст "
                                           "после применения фильтра")
            print(f"Первые фильмы в списке: {movie_titles}")
