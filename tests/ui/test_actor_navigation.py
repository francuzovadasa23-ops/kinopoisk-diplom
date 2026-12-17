from selenium.webdriver.remote.webdriver import WebDriver
from allure import description, feature, severity, severity_level, step, title
from tests.ui.pages.movie_page import MoviePage
from tests.ui.pages.actor_page import ActorPage


@feature("UI: Переход к актёру")
@severity(severity_level.NORMAL)
class TestActorNavigation:
    """Тесты перехода к странице актёра с карточки фильма."""

    @title("Переход к странице актёра через клик")
    @description(
        "На странице фильма кликаем по первому актёру "
        "и проверяем, что открылась страница актёра с правильным именем. "
    )
    def test_actor_navigation(self, driver: WebDriver) -> None:
        """Тест перехода к странице актёра."""
        movie_page = MoviePage(driver)
        actor_page = ActorPage(driver)

        with step("Открываем карточку фильма 'Джентльмены' (ID 1143242)"):
            driver.get("https://www.kinopoisk.ru/film/1143242/")

        with step("Закрываем модальное окно через JavaScript"):
            movie_page.close_modal_via_js()

        with step("Проверяем, что открылась страница фильма"):
            is_loaded = movie_page.is_movie_page_loaded("Джентльмены")
            assert is_loaded, "Не удалось загрузить страницу фильма"

        with step("Получаем имя первого актёра"):
            actor_name = movie_page.get_first_actor_name()
            assert actor_name, "Не удалось найти актёров на странице фильма"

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
                f"Имя актёра в заголовке не совпадает с ожидаемым '{actor_name}'"
            )
