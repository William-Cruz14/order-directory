
import shutil
from pathlib import Path

from decouple import config

from logger import get_logger

LOGGER = get_logger("orchestrator-files")
ROOT = config("PATH_ROOT")


class FileOrchestrator:

    def __init__(self, root, logger):
        self.root = root
        self.logger = logger


    def scan_directories_for_file(self) -> list:
        """
        Função responsável por escanear os diretórios e retornar uma lista com
        os arquivos do tipo .mp4.
        Returns:
            list_files (list) : Retorna uma lista com os arquivos .mp4 fora do padrão
            esperado ou uma lista vazia [] caso não encontre nenhum arquivo
        """
        path_root = Path(self.root)
        list_files = []

        try:
            for file in path_root.glob("*"):
                if file.is_file():
                    if file.suffix == ".mp4" or file.suffix == ".mkv":
                        list_files.append(file)

            if len(list_files) > 0:
                self.logger.info(
                    f"Foram encontrados {len(list_files)} arquivos fora do padrão."
                )
                return list_files
            else:
                self.logger.info("Nenhum arquivo encontrado fora do padrão.")
                return []

        except Exception as e:
            self.logger.exception(f"Ocorreu um erro ao tentar listar os arquivos {e}")
            raise

    def creator_directory(self, dir_name: str) -> Path | None:
        """
        Função responsável por criar o diretório com o nome do filme.
        Args:
            dir_name (str): Nome do diretório que será criado
        Returns:
            Path: O caminho completo do diretório criado ou None caso contrário
        """
        path_root = Path(self.root)

        try:
            self.logger.info(f"Criando pasta com o nome do filme: {dir_name}")
            Path(path_root, dir_name).mkdir(parents=True, exist_ok=True)
            dir_created = Path(path_root, dir_name).resolve()

            if dir_created.is_dir():
                return dir_created

        except Exception as exc:
            self.logger.exception(f"Ocorreu um erro ao tentar criar a pasta: {exc}")
            raise

    def move_files_to_folder(self, file_name: str, name_directory: str) ->  Path | None:
        """
        Função responsável por mover os arquivos para a pasta criada com o nome do
        filme.
        Args:
            file_name (str): Nome do arquivo que será movido
            name_directory (str): Nome da pasta para onde o arquivo será movido
        Returns:
            Path: O caminho completo do arquivo movido.
        """
        path_root = Path(self.root)
        try:
            src_file = Path(path_root, file_name).resolve()
            dst_dir = Path(path_root, name_directory).resolve()
            dst_file = Path(dst_dir, file_name).resolve()

            if dst_file.exists():
                self.logger.warning(f"Arquivo {file_name} já existe na pasta {name_directory}")
                return None

            self.logger.info(
                f"Movendo o arquivo {file_name} para a pasta {name_directory}"
            )
            if src_file.is_file() and dst_dir.is_dir():
                shutil.move(str(src_file), str(dst_dir))

            file_moved = Path(dst_dir, file_name).resolve()

            if file_moved.is_file():
                self.logger.info(f"Arquivo {file_name} foi movido com sucesso.")
                return file_moved

        except Exception as exc:
            self.logger.exception(f"Ocorreu um erro ao tentar mover o arquivo: {exc}")
            raise


    def rename_file(self ,file_name: str, new_name: str) -> Path | None:
        """
        Função responsável por renomear o arquivo para o nome do filme.
        Args:
            file_name (str): Nome do arquivo que será renomeado
            new_name (str): Novo nome do arquivo
        Returns:
            Path: O caminho completo do arquivo renomeado ou None caso contrário
        """
        path_root = Path(self.root)
        try:
            if Path(path_root, new_name).exists():
                self.logger.warning(f"Arquivo {new_name} já existe.")
                return None

            self.logger.info(f"Renomeando o arquivo {file_name} para {new_name}")
            Path(path_root, file_name).rename(Path(path_root, new_name))
            file_renamed = Path(path_root, new_name).resolve()

            if file_renamed.is_file():
                self.logger.info(f"Arquivo {file_name} foi renomeado com sucesso.")
                return file_renamed

        except Exception as exc:
            self.logger.exception(
                f"Ocorreu um erro ao tentar renomear o arquivo: {exc}"
            )
            raise

if __name__ == "__main__":
    my_logger = LOGGER
    my_root = ROOT

    obj_file = FileOrchestrator(root=my_root, logger=my_logger)
    files = obj_file.scan_directories_for_file()
    if isinstance(files, list):
        for f in files:
            print(f.name)