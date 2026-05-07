import logging


def get_logger(name: str):
    logging.basicConfig(
        filename="../log-script.log",
        encoding="utf-8",
        filemode="a",
        level=logging.INFO,
        format="{asctime} - {levelname} - {name} - {message}",
        style="{",
        datefmt="%Y-%m-%d %H:%M",
    )

    return logging.getLogger(name)



if __name__ == "__main__":
    logger = get_logger("script-logger")
    logger.info("teste")