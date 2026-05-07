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
        MovieResponse: Objeto com as informações do filme
    """
    try:
        file = pathlib.Path(file_path)
        logger.info(f"Extraindo informações do arquivo {file_path}")
        info = guessit(file.name)

        if info.get('year') is not None:
            return get_info_tmdb(info.get('title', file.stem), year=info.get('year'))
        else:
            return get_info_tmdb(info.get('title', file.stem))


    except Exception as exc:
        logger.error(
            f"Ocorreu um erro ao tentar extrair as informações do arquivo: {exc}")
        raise


if __name__ == "__main__":
    test_alternative = (
        "Garfield--H264--HACKE!R-2025.mp4"
    )
    print(info_file(test_alternative))