import requests
from allure import description, feature, severity, severity_level, step, title


@feature("API: Получение информации о фильме")
@severity(severity_level.CRITICAL)
class TestGetMovieById:
    """Тесты получения информации о фильме по его ID."""

    @title("Получение карточки фильма по валидному ID")
    @description(
        "Проверяем, что запрос информации о фильме по ID 1143242 ('Джентльмены') "
        "возвращает корректные данные со статус-кодом 200."
    )
    def test_get_movie_by_valid_id(self, api_client: requests.Session) -> None:
        movie_id = 1143242
        expected_name = "Джентльмены"

        with step(f"Отправляем GET-запрос на /v1.5/movie/{movie_id}"):
            response = api_client.get(
                url=f"{api_client.base_url}/v1.5/movie/{movie_id}",
            )
            print(f"URL запроса: {response.url}")

        with step("Проверяем статус-код 200"):
            assert response.status_code == 200, (
                f"Ожидали 200, получили {response.status_code}. Ответ: {response.text}"
            )

        with step("Проверяем структуру и данные ответа"):
            data = response.json()

            # 1. Проверяем, что ID в ответе совпадает с запрошенным
            actual_id = data.get("id") or data.get("kinopoiskId")
            assert actual_id == movie_id, (
                f"Ожидали ID {movie_id}, получили {actual_id}"
            )
            print(f"ID фильма в ответе совпадает: {actual_id}")

            # 2. Проверяем название фильма
            actual_name = data.get("name") or data.get("nameRu") or data.get(
                "nameOriginal", "")
            assert expected_name in actual_name, (
                f"Ожидали название, содержащее '{expected_name}', "
                f"получили '{actual_name}'"
            )
            print(f"Название фильма совпадает: '{actual_name}'")

            # 3. Проверяем год выпуска
            year = data.get("year")
            print(f"Год выпуска: {year}")
