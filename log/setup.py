import logging
import os
from config import LOG_LEVEL


logger =logging.getLogger()
logger.setLevel(getattr(logging, LOG_LEVEL.upper()))

LOG_FILE = os.path.join('log', "app.log")

file_handler=logging.FileHandler(LOG_FILE)
file_handler.setLevel(logging.INFO)

formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
file_handler.setFormatter(formatter)

logger.addHandler(file_handler)
