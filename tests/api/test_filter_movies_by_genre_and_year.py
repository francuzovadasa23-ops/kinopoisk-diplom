import pytest
import requests
from allure import description, feature, severity, severity_level, step, title
from config.settings import Settings


GENRE_CRIMINAL = Settings.GENRE_CRIMINAL
YEARS_RANGE_2019_2020 = Settings.YEARS_RANGE_2019_2020
SORT_FIELD_RATING = Settings.SORT_FIELD_RATING
FILTER_LIMIT = Settings.FILTER_LIMIT
SORT_TYPE_DESC = Settings.SORT_TYPE_DESC


@pytest.mark.api
@feature("API: Фильтрация фильмов")
@severity(severity_level.NORMAL)
class TestMovieFilter:
    """Тесты фильтрации фильмов через API."""

    @title(f"Фильтрация фильмов по жанру '{GENRE_CRIMINAL}' "
           f"и году {YEARS_RANGE_2019_2020}")
    @description(
        f"Проверяем, что фильтрация по жанру '{GENRE_CRIMINAL}', "
        f"году '{YEARS_RANGE_2019_2020}' "
        f"с сортировкой по рейтингу возвращает релевантный список фильмов."
    )
    def test_filter_movies_by_genre_and_year(
            self, api_client: requests.Session) -> None:
        with step(
                f"Отправляем GET-запрос на /v1.5/movie с параметрами: "
                f"жанр='{GENRE_CRIMINAL}', год='{YEARS_RANGE_2019_2020}', "
                f"сортировка='{SORT_FIELD_RATING}'"):

            response = api_client.get(
                url=f"{api_client.base_url}/v1.5/movie",
                params={
                    "genres.name": GENRE_CRIMINAL,
                    "year": YEARS_RANGE_2019_2020,
                    "limit": FILTER_LIMIT,
                    "sortField": SORT_FIELD_RATING,
                    "sortType": SORT_TYPE_DESC,
                },
            )
            print(f"URL запроса: {response.url}")

        with step("Проверяем статус-код 200"):
            assert response.status_code == 200, (
                f"Ожидали 200, получили {response.status_code}. "
                f"Ответ: {response.text}"
            )

        with step("Проверяем структуру ответа"):
            data = response.json()

            movies_list = data.get("docs")

            assert isinstance(movies_list, list), (
                "Список фильмов должен быть массивом")
            assert len(movies_list) > 0, (
                "Список фильмов пуст после применения фильтров")
            print(f"Найдено фильмов: {len(movies_list)}")

        with step(f"Проверяем, что фильмы соответствуют году "
                  f"из диапазона {YEARS_RANGE_2019_2020}"):
            first_movie = movies_list[0]
            movie_year = first_movie.get("year")

            if isinstance(movie_year, list):
                movie_year = movie_year[0]

            # Проверяем, что год попадает в диапазон 2019-2020
            assert movie_year is not None, "У фильма отсутствует год выпуска"
            assert 2019 <= int(movie_year) <= 2020, (
                f"Ожидали год в диапазоне {YEARS_RANGE_2019_2020}, "
                f"получили {movie_year}"
            )
            print(f"Год первого фильма в диапазоне: {movie_year}")

            # Проверяем жанр
            genres = first_movie.get("genres", [])
            if genres:
                genre_names = [g.get("name", "") for g in genres]
                print(f"Жанры фильма: {', '.join(genre_names)}")
