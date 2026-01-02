"""Configuration with environment overrides."""
import os


DEBUG = os.getenv("DEBUG", "True").lower() in ("1", "true", "yes")
TIMEZONE = os.getenv("TIMEZONE", "UTC")
