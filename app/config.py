import os

DEBUG = os.getenv("APP_DEBUG", "False").lower() in ("1", "true", "yes")
TIMEZONE = os.getenv("APP_TIMEZONE", "UTC")
