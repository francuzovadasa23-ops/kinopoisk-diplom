from selenium.webdriver.remote.webdriver import WebDriver
from allure import description, feature, severity, severity_level, step, title
from tests.ui.pages.filtered_movies_page import FilteredMoviesPage


@feature("UI: Комбинированная фильтрация")
@severity(severity_level.NORMAL)
class TestCombinedFilter:
    """Тесты комбинированной фильтрации фильмов."""

    @title("Комбинированная фильтрация: Жанр + Год + Страна")
    @description(
        "Проверяем сценарий применения нескольких фильтров одновременно. "
        "Используем жанр 'Драмы' "
        "и добавляем дополнительные фильтры '2021 год' и 'Россия'."
    )
    def test_combined_filter_drama_2021_russia(self, driver: WebDriver) -> None:
        """Тест комбинированной фильтрации через UI."""
        filtered_page = FilteredMoviesPage(driver)

        genre = "Драмы"
        year = "2021"
        country = "Россия"

        with step("Открываем страницу жанра 'Драмы'"):
            driver.get("https://www.kinopoisk.ru/lists/movies/genre--drama/")

        with step("Закрываем модальное окно через JavaScript"):
            filtered_page.close_modal_via_js()

        with step("Проверяем, что открылась страница жанра 'Драмы'"):
            is_loaded = filtered_page.is_genre_page_loaded(genre)
            assert is_loaded, f"Не удалось загрузить страницу жанра '{genre}'"

        with step("Выбираем фильтр 'Годы' = 2021"):
            filtered_page.select_year(year)

        with step("Выбираем фильтр 'Страны' = Россия"):
            filtered_page.select_country(country)

        with step("Проверяем, что список фильмов не пуст"):
            movies_count = filtered_page.get_movies_count()
            assert movies_count > 0, ("Список фильмов пуст после применения "
                                      "комбинированных фильтров")
            print(f"Найдено фильмов: {movies_count}")
