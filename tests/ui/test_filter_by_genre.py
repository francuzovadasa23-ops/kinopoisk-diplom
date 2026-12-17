from selenium.webdriver.remote.webdriver import WebDriver
from allure import description, feature, severity, severity_level, step, title
from tests.ui.pages.categories_page import CategoriesPage
from tests.ui.pages.genres_list_page import GenresListPage
from tests.ui.pages.filtered_movies_page import FilteredMoviesPage


@feature("UI: Фильтрация фильмов")
@severity(severity_level.CRITICAL)
class TestFilterByGenre:
    """Тесты фильтрации фильмов по жанру на UI Кинопоиска."""

    @title("Фильтрация фильмов по жанру 'Драмы'")
    @description(
        "Проверяем полный сценарий выбора жанра: "
        "переход в категории -> кнопка 'Жанры' -> выбор 'Драмы' "
        "-> проверка списка фильмов. "
    )
    def test_filter_by_genre_drama(self, driver: WebDriver) -> None:
        """Тест фильтрации фильмов по жанру 'Драмы'."""

        categories_page = CategoriesPage(driver)
        genres_list_page = GenresListPage(driver)
        filtered_page = FilteredMoviesPage(driver)

        with step("Открываем страницу категорий фильмов"):
            categories_page.open_categories_page()

        with step("Закрываем модальное окно через JavaScript"):
            categories_page.close_modal_via_js()

        with step("Нажимаем на кнопку 'Жанры'"):
            categories_page.click_genres_button()

        with step("Выбираем жанр 'Драмы' из списка"):
            genres_list_page.select_genre("Драмы")

        with step("Проверяем, что загрузилась страница с жанром 'Драмы'"):
            is_loaded = filtered_page.is_genre_page_loaded("Драмы")
            assert is_loaded, "Заголовок страницы не содержит 'Драмы'"
            print(f"URL страницы: {driver.current_url}")

        with step("Проверяем, что на странице отображаются фильмы"):
            movie_titles = filtered_page.get_first_movie_titles()
            assert len(movie_titles) > 0, "Список фильмов пуст после применения фильтра"
            print(f"Первые фильмы в списке: {movie_titles}")
