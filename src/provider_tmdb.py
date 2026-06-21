from http import HTTPStatus

import requests
from decouple import config
from urllib.parse import quote

from dto_movie import MovieResponse
from logger import get_logger

TMDB_API = config('TMDB_API_KEY')
URL_MOVIE = config("URL_SEARCH_MOVIE")

logger = get_logger("provider-tmdb")

def get_info_tmdb(title: str, year: int | None = None):
    """
    Função responsável por buscar as informações do filme ou série na TMDB
    Args:
        title (str): Nome do filme ou série
        year (int): Ano de lançamento
    Returns:
        MovieResponse: Objeto com as informações do filme
    """

    movie_url = URL_MOVIE

    try:
        query = f"{movie_url}?query={quote(title)}&language=pt-BR"
        if year:
            query = f"{query}&year={year}"

        response = requests.get(
            query,
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {TMDB_API}",
            },
        )

        logger.info(f"Buscando os dados do filme {title}")

        if response.status_code == HTTPStatus.OK:
            if len(response.json().get("results")) > 0:
                logger.info("Dados obtidos com sucesso!")
                items = response.json().get("results")
                if year:
                    for item in items:
                        if str(year) in item.get("release_date"):
                            return MovieResponse(**item)

                return MovieResponse(**items[0])

    except Exception as exc:
        logger.exception(f"Ocorreu um erro na execução do script: {exc}")
        raise


if __name__ == "__main__":
    print(get_info_tmdb(title="Avatar - O Caminho da Água", year=2022))