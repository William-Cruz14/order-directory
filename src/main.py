import pathlib

from decouple import config

from logger import get_logger
from orchestrator_files import FileOrchestrator
from utils.tools_info import info_file

path_root = config("PATH_ROOT")

if __name__ == "__main__":
    logger = get_logger("main")
    logger.info("Iniciando o processo de organização dos arquivos.")

    orchest = FileOrchestrator(path_root, logger)

    files = orchest.scan_directories_for_file()
    print(files)
    for file in files:
        movie_file = pathlib.Path(file)

        if "tmdbid" not in movie_file.stem:
            data_movie = info_file(movie_file.name)
            new_name_file = (
                f"{data_movie.title} ({data_movie.release_date.split("-")[0]}) "
                f"[tmdbid-{data_movie.id}]{movie_file.suffix}"
            )
            new_name_dir = (f"{data_movie.title} "
                            f"({data_movie.release_date.split("-")[0]})")
            orchest.rename_file(movie_file.name, new_name_file)
            orchest.creator_directory(new_name_dir)
            orchest.move_files_to_folder(new_name_file, new_name_dir)


    logger.info("Processo de organização dos arquivos finalizado.")


