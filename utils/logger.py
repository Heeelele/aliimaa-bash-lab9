# utils/logger.py

import logging
from datetime import datetime
from pathlib import Path


def setup_logger():
    """Логгер тохируулах"""

    logger = logging.getLogger("app")
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    Path("logs").mkdir(exist_ok=True)

    # Лог файл үүсгэх
    file_handler = logging.FileHandler(
        f"logs/app_{datetime.now().strftime('%Y%m%d')}.log",
        encoding="utf-8"
    )
    file_handler.setLevel(logging.ERROR)

    # Консолд хэвлэх
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # Формат тохируулах
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


# Глобал логгер
logger = setup_logger()

