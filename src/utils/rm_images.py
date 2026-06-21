import pathlib

def remove_images(path: str):
    """Função responsável por remover as imagens da pasta."""
    try:
        path = pathlib.Path(path)
        for file in path.iterdir():
            if file.is_file():
                if file.suffix == ".jpg" or file.suffix == ".png":
                    file.unlink()
    except Exception as e:
        print(e)

if __name__ == "__main__":
    remove_images("./testes")