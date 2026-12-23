import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from allure import (description, feature, story, severity,
                    severity_level, step, title)
from tests.ui.pages.filtered_movies_page import FilteredMoviesPage
from config.settings import Settings


GENRE_DRAMA = Settings.GENRE_DRAMA
YEAR_2021 = Settings.YEAR_2021
COUNTRY_RUSSIA = Settings.COUNTRY_RUSSIA
GENRE_DRAMA_URL = Settings.GENRE_DRAMA_URL


@pytest.mark.ui
@feature("UI-тесты Кинопоиск")
@story("Комбинированная фильтрация")
@severity(severity_level.NORMAL)
class TestCombinedFilter:
    """Тесты комбинированной фильтрации фильмов."""

    @title(f"Комбинированная фильтрация: "
           f"{GENRE_DRAMA} + {YEAR_2021} + {COUNTRY_RUSSIA}")
    @description(
        f"Проверяем сценарий применения нескольких фильтров одновременно. "
        f"Используем жанр '{GENRE_DRAMA}' "
        f"и добавляем дополнительные фильтры "
        f"'{YEAR_2021} год' и '{COUNTRY_RUSSIA}'."
    )
    def test_combined_filter(self, driver: WebDriver) -> None:
        """Тест комбинированной фильтрации через UI."""
        filtered_page = FilteredMoviesPage(driver)

        with step(f"Открываем страницу жанра '{GENRE_DRAMA}'"):
            driver.get(GENRE_DRAMA_URL)

        with step("Закрываем модальное окно через JavaScript"):
            filtered_page.close_modal_via_js()

        with step(f"Проверяем, что открылась страница жанра '{GENRE_DRAMA}'"):
            is_loaded = filtered_page.is_genre_page_loaded(GENRE_DRAMA)
            assert is_loaded, (f"Не удалось загрузить страницу жанра "
                               f"'{GENRE_DRAMA}'")

        with step(f"Выбираем фильтр 'Годы' = {YEAR_2021}"):
            filtered_page.select_year(YEAR_2021)

        with step(f"Выбираем фильтр 'Страны' = {COUNTRY_RUSSIA}"):
            filtered_page.select_country(COUNTRY_RUSSIA)

        with step("Проверяем, что список фильмов не пуст"):
            movies_count = filtered_page.get_movies_count()
            assert movies_count > 0, ("Список фильмов пуст после применения "
                                      "комбинированных фильтров")
            print(f"Найдено фильмов: {movies_count}")
