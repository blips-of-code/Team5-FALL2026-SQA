import logging
import os

LOG_DIRECTORY = "forensic-results"
LOG_FILE = os.path.join(LOG_DIRECTORY, "forensic.log")

os.makedirs(LOG_DIRECTORY, exist_ok=True)


def get_forensic_logger(component_name):
    logger = logging.getLogger(component_name)
    logger.setLevel(logging.DEBUG)

    if not logger.handlers:
        file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)

        formatter = logging.Formatter(
            "%(asctime)s %(levelname)s component=%(name)s function=%(funcName)s %(message)s",
            datefmt="%Y-%m-%dT%H:%M:%S%z"
        )

        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    logger.propagate = False
    return logger
