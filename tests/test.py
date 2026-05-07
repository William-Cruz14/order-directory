

from pathlib import Path

import pytest

from logger import get_logger
from orchestrator_files import FileOrchestrator


@pytest.fixture
def example_file_orchestrator(tmp_path):
    file01 = tmp_path / "teste01.mp4"
    file02 = tmp_path / "teste02.mp4"
    file03 = tmp_path / "teste03.mkv"

    file01.touch()
    file02.touch()
    file03.touch()

    logger = get_logger("test")
    file_orc = FileOrchestrator(
        root=tmp_path, logger=logger
    )

    return file_orc


def test_escaneando_pasta_de_origem(example_file_orchestrator):
    scan_action = example_file_orchestrator.scan_directories_for_file()

    assert len(scan_action) >= 3
    assert not len(scan_action) == 0
    assert isinstance(scan_action, list)



def test_criando_pasta(example_file_orchestrator):
    create_action = example_file_orchestrator.creator_directory("opa")

    assert create_action is not None and create_action.is_dir()
    assert isinstance(create_action, Path)



def test_movendo_arquivo_para_pasta(example_file_orchestrator):
    create_dir = example_file_orchestrator.creator_directory("aqui")
    move_action = example_file_orchestrator.move_files_to_folder(
        "teste02.mp4", "aqui"
    )

    assert create_dir is not None and create_dir.is_dir()
    assert move_action is not None and move_action.is_file()
    assert isinstance(move_action, Path)



def test_rename_file(example_file_orchestrator):
    name_file = "teste02.mp4"

    rename_action = example_file_orchestrator.rename_file(name_file, "filme")

    assert rename_action is not None and rename_action.is_file()
    assert name_file != rename_action.name
    assert isinstance(rename_action, Path)
    
