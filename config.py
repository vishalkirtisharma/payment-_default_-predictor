from decouple import config

APP_NAME = config("APP_NAME")
APP_VERSION = config("APP_VERSION")

HOST = config("HOST", default="127.0.0.1")
PORT = config("PORT", default=8000, cast=int)

LOG_LEVEL = config("LOG_LEVEL", default="INFO")