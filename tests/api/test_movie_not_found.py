import pytest
import requests
from allure import description, feature, severity, severity_level, step, title
from config.settings import Settings


NON_EXISTENT_MOVIE_ID = Settings.NON_EXISTENT_MOVIE_ID


@pytest.mark.api
@feature("API: Негативные сценарии")
@severity(severity_level.NORMAL)
class TestMovieNotFound:
    """Тесты обработки несуществующих ресурсов."""

    @title(f"Получение ошибки 404 при запросе несуществующего ID "
           f"({NON_EXISTENT_MOVIE_ID})")
    @description(
        f"Проверяем, что запрос информации о фильме "
        f"с заведомо несуществующим ID ({NON_EXISTENT_MOVIE_ID}) "
        f"возвращает корректную ошибку 404 Not Found с ожидаемым сообщением."
    )
    def test_movie_not_found(self, api_client: requests.Session) -> None:
        fake_movie_id = NON_EXISTENT_MOVIE_ID

        with step(f"Отправляем GET-запрос на /v1.5/movie/{fake_movie_id}"):
            response = api_client.get(
                url=f"{api_client.base_url}/v1.5/movie/{fake_movie_id}",
            )
            print(f"URL запроса: {response.url}")

        with step("Проверяем, что статус-код равен 404 (Not Found)"):
            assert response.status_code == 404, (
                f"Ожидали 404, получили {response.status_code}. "
                f"Ответ: {response.text}"
            )

        with step("Проверяем структуру и текст сообщения об ошибке"):
            data = response.json()

            # Проверяем точное совпадение полей,
            # которые вернул API по спецификации
            assert (
                    data.get("statusCode") == 404
            ), "В ответе отсутствует statusCode: 404"
            assert data.get("error") == "Not Found", (
                "В ответе отсутствует error: 'Not Found'")
            assert "id ничего не найдено" in data.get("message", ""), (
                f"Сообщение об ошибке не соответствует ожидаемому. "
                f"Получено: {data.get('message')}"
            )

            print(f"Получена ожидаемая ошибка 404: {data}")
