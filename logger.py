import logging
from pathlib import Path

from logging.handlers import RotatingFileHandler

LOG_DIR = Path("log")
LOG_DIR.mkdir(exist_ok=True)

def build_logger(name: str, filename: str):
    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    handler = RotatingFileHandler(
        LOG_DIR / filename,
        maxBytes=10 * 1024 * 1024,  # 10 MB
        backupCount=3,
        encoding="utf-8",
    )

    formatter = logging.Formatter(
        "[%(asctime)s] %(levelname)s: %(message)s"
    )

    handler.setFormatter(formatter)

    logger.addHandler(handler)

    return logger
