import logging
import os
from logging.handlers import RotatingFileHandler

os.makedirs("logs",exist_ok=True)

logger = logging.getLogger("rag-app-logger")
logger.setLevel(logging.DEBUG)

formatter = logging.Formatter(
    fmt="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S"
)

app_file_handler = RotatingFileHandler(
    "logs/app.log",
    maxBytes=10 * 1024 * 1024,  # 10 MB
    backupCount=5
)

app_file_handler.setLevel(logging.DEBUG)
app_file_handler.setFormatter(formatter)

error_file_handler = RotatingFileHandler(
    "logs/error.log",
    maxBytes=10 * 1024 * 1024,  # 10 MB
    backupCount=5
)

error_file_handler.setLevel(logging.ERROR)
error_file_handler.setFormatter(formatter)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)
console_handler.setFormatter(formatter)

logger.addHandler(app_file_handler)
logger.addHandler(error_file_handler)
logger.addHandler(console_handler)
