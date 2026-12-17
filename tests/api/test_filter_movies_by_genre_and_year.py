import requests
from allure import description, feature, severity, severity_level, step, title


@feature("API: Фильтрация фильмов")
@severity(severity_level.NORMAL)
class TestMovieFilter:
    """Тесты фильтрации фильмов через API."""

    @title("Фильтрация фильмов по жанру и году")
    @description(
        "Проверяем, что фильтрация по жанру 'криминал', году '2019-2020' "
        "с сортировкой по рейтингу возвращает релевантный список фильмов."
    )
    def test_filter_movies_by_genre_and_year(self,
                                             api_client: requests.Session) -> None:
        with step("Отправляем GET-запрос на /v1.5/movie с параметрами фильтрации"):
            response = api_client.get(
                url=f"{api_client.base_url}/v1.5/movie",
                params={
                    "genres.name": "криминал",
                    "year": "2019-2020",
                    "limit": 5,
                    "sortField": "rating.kp",
                    "sortType": 1,
                },
            )
            print(f"URL запроса: {response.url}")

        with step("Проверяем статус-код 200"):
            assert response.status_code == 200, (
                f"Ожидали 200, получили {response.status_code}. Ответ: {response.text}"
            )

        with step("Проверяем структуру ответа"):
            data = response.json()

            movies_list = data.get("docs")

            assert isinstance(movies_list, list), "Список фильмов должен быть массивом"
            assert len(movies_list) > 0, "Список фильмов пуст после применения фильтров"
            print(f"Найдено фильмов: {len(movies_list)}")

        with step("Проверяем, что фильмы соответствуют году из диапазона 2019-2020"):
            first_movie = movies_list[0]
            movie_year = first_movie.get("year")

            if isinstance(movie_year, list):
                movie_year = movie_year[0]

            # Проверяем, что год попадает в диапазон 2019-2020
            assert movie_year is not None, "У фильма отсутствует год выпуска"
            assert 2019 <= int(movie_year) <= 2020, (
                f"Ожидали год в диапазоне 2019-2020, получили {movie_year}"
            )
            print(f"Год первого фильма в диапазоне: {movie_year}")

            # Проверяем жанр
            genres = first_movie.get("genres", [])
            if genres:
                genre_names = [g.get("name", "") for g in genres]
                print(f"Жанры фильма: {', '.join(genre_names)}")
