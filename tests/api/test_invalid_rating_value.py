import pytest
import requests
from allure import description, feature, severity, severity_level, step, title
from config.settings import Settings


INVALID_RATING_KP = Settings.INVALID_RATING_KP
FILTER_LIMIT = Settings.FILTER_LIMIT


@pytest.mark.api
@feature("API: Негативные сценарии")
@severity(severity_level.NORMAL)
class TestMovieNegative:
    """Негативные тесты API Кинопоиска."""

    @title(f"Невалидный рейтинг ({INVALID_RATING_KP})")
    @description(
        f"Проверяем, что API корректно обрабатывает некорректные данные. "
        f"Запрос с рейтингом {INVALID_RATING_KP} (максимально возможный 10) "
        f"должен вернуть ошибку 400 Bad Request."
    )
    def test_invalid_rating_value(self, api_client: requests.Session) -> None:
        with step(f"Отправляем GET-запрос с невалидным рейтингом "
                  f"rating.kp={INVALID_RATING_KP}"):
            response = api_client.get(
                url=f"{api_client.base_url}/v1.5/movie",
                params={
                    "rating.kp": INVALID_RATING_KP,
                    "limit": FILTER_LIMIT,
                },
            )
            print(f"URL запроса: {response.url}")

        with step("Проверяем, что статус-код равен 400 (Bad Request)"):
            assert response.status_code == 400, (
                f"Ожидали 400, получили {response.status_code}. "
                f"Ответ: {response.text}"
            )

        with (step("Проверяем, что в ответе есть сообщение об ошибке")):
            data = response.json()

            # Проверяем наличие поля message, error и statusCode
            # в ответе об ошибке
            assert (
                    "message" in data
                    or "error" in data
                    or "statusCode" in data
            ), f"В ответе об ошибке отсутствует описание. Ответ: {data}"
            print(f"Получена ожидаемая ошибка: {data}")
