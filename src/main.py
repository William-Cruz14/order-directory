import pathlib

from decouple import config

from logger import get_logger
from orchestrator_files import FileOrchestrator
from utils.tools_info import info_file
from utils.rm_images import remove_images

path_root = config("PATH_ROOT")

if __name__ == "__main__":
    logger = get_logger("main")
    logger.info("Iniciando o processo de organização dos arquivos.")

    orchest = FileOrchestrator(path_root, logger)

    files = orchest.scan_directories_for_file()

    for file in files:
        movie_file = pathlib.Path(file)

        if "tmdbid" not in movie_file.stem:
            data_movie = info_file(movie_file.name)
            if data_movie is None:
                logger.warning(f"Não foi possível obter informações sobre o filme {movie_file.name}")
                continue

            if ":" in data_movie.title:
                data_movie.title = data_movie.title.replace(":", "-")
 
            new_name_file = (
                f"{data_movie.title} ({data_movie.release_date.split("-")[0]}) "
                f"[tmdbid-{data_movie.id}]{movie_file.suffix}"
            )
            new_name_dir = (f"{data_movie.title} "
                            f"({data_movie.release_date.split("-")[0]})")
            orchest.rename_file(movie_file.name, new_name_file)
            orchest.creator_directory(new_name_dir)
            orchest.move_files_to_folder(new_name_file, new_name_dir)
            logger.info(f"Arquivo {new_name_file} organizado com sucesso.")

    logger.info("Removendo imagens temporárias.")
    remove_images(path_root)

    logger.info("Processo de organização dos arquivos finalizado.")


