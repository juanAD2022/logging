import logging
from logging.handlers import RotatingFileHandler
import os

# Crear carpeta de logs si no existe
LOG_DIR = "log"
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

LOG_NAME = "my_app_logger"
LOG_FILE = os.path.join(LOG_DIR, "app.log")

MAX_FILE_SIZE = 5 * 1024 * 1024
BACKUP_COUNT = 3

NIVEL_CONSOLE = logging.DEBUG  
NIVEL_LOG = logging.ERROR  

def getlogger():
    logger = logging.getLogger(LOG_NAME)

    # Evitar múltiples handlers duplicados
    if logger.hasHandlers():
        return logger
    logger.setLevel(min(NIVEL_CONSOLE, NIVEL_LOG))

    # ---------- Handler: Archivo (Rotativo) ----------
    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=MAX_FILE_SIZE,
        backupCount=BACKUP_COUNT,
        encoding="utf-8"
    )
    file_handler.setLevel(NIVEL_LOG)  # >= INFO al archivo

    # ---------- Handler: Consola ----------
    console_handler = logging.StreamHandler()
    console_handler.setLevel(NIVEL_CONSOLE)  

    # Formato de log
    formatter = logging.Formatter(
        '%(asctime)s | %(levelname)s | %(message)s'
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    # Agregar ambos handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
