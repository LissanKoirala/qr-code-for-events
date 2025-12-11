import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

import config


def _setup_logger() -> logging.Logger:
    logger = logging.getLogger("zoho_mail_standalone")
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")

    log_path = Path(config.LOG_PATH)
    try:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = RotatingFileHandler(log_path, maxBytes=2_000_000, backupCount=5)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    except OSError as error:
        print(f"Logging to file disabled: {error}")

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)
    return logger


LOGGER = _setup_logger()


def log_info(message: str) -> None:
    LOGGER.info(message)


def log_warning(message: str) -> None:
    LOGGER.warning(message)


def log_error(message: str) -> None:
    LOGGER.error(message)
