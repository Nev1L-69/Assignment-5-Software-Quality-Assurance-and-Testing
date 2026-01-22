import logging
import os

def get_logger():
    os.makedirs("logs", exist_ok=True)
    log_file = "logs/test.log"

    logger = logging.getLogger("UI_Tests")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
