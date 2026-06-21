import pathlib

from guessit import guessit

from dto_movie import MovieResponse
from logger import get_logger
from provider_tmdb import get_info_tmdb

logger = get_logger("tools-str")

def info_file(file_path: str) -> MovieResponse:
    """
    Função responsável por extrair as informações do arquivo.
    Args:
        file_path (str): Caminho do arquivo
    Returns:
        info: Objeto com as informações do filme
    """
    try:
        file = pathlib.Path(file_path)
        logger.info(f"Extraindo informações do arquivo {file_path}")
        meta_info = guessit(file.name)
        title = meta_info.get('title', file.stem)

        if meta_info.get("alternative_title") is not None:
            title = f"{title}{meta_info.get("alternative_title")}"

        info_movie = get_info_tmdb(
            title=title,
            year=meta_info.get("year", None)
        )
        logger.info(f"Informações do filme {info_movie.title} extraídas com sucesso.")
        return MovieResponse(
            id=info_movie.id,
            title=info_movie.title,
            release_date=info_movie.release_date
        )
    except Exception as exc:
        logger.error(
            f"Ocorreu um erro ao tentar extrair as informações do arquivo: {exc}")
        raise


if __name__ == "__main__":
    test_alternative = (
        "Avatar O Caminho da Água 2022.mp4"
    )
    print(info_file(test_alternative))