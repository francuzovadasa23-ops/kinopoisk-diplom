import requests
from allure import description, feature, severity, severity_level, step, title


@feature("API: Поиск фильмов")
@severity(severity_level.CRITICAL)
class TestMovieSearch:
    """Тесты поиска фильмов через API poiskkino.dev."""

    @title("Поиск фильма по валидному названию")
    @description(
        "Проверяем, что поиск по названию 'Джентльмены' "
        "возвращает релевантные результаты. "
        "Проверяем статус-код, структуру ответа и содержание первого элемента."
    )
    def test_search_movie_by_name(self, api_client: requests.Session) -> None:
        with step("Отправляем GET-запрос на /v1.5/movie/search "
                  "с параметром 'Джентльмены'"):
            response = api_client.get(
                url=f"{api_client.base_url}/v1.5/movie/search",
                params={"query": "Джентльмены", "limit": 10, "page": 1},
            )
            print(f"URL запроса: {response.url}")

        with step("Проверяем статус-код 200"):
            assert response.status_code == 200, (
                f"Ожидали 200, получили {response.status_code}. Ответ: {response.text}"
            )

        with step("Проверяем структуру ответа"):
            data = response.json()
            assert "docs" in data, "В ответе отсутствует поле 'docs'"
            assert isinstance(data["docs"], list), "Поле 'docs' должно быть списком"
            assert len(data["docs"]) > 0, "Список фильмов пуст"
            print(f"Найдено фильмов: {len(data['docs'])}")

        with step("Проверяем, что первый фильм содержит 'Джентльмены' в названии"):
            first_movie_name: str = data["docs"][0].get(
                "name", "") or data["docs"][0].get("nameRu", "")
            assert "Джентльмены" in first_movie_name, (
                f"Ожидали 'Джентльмены' в названии, получили '{first_movie_name}'"
            )
            print(f"Первый фильм: '{first_movie_name}'")

        with step("Проверяем, что у фильма есть ID"):
            film_id = data["docs"][0].get("id") or data["docs"][0].get("kinopoiskId")
            assert film_id is not None, "У первого фильма отсутствует ID"
            print(f"ID фильма: {film_id}")
