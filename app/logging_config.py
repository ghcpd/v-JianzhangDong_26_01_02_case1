"""Module that configures package-wide logging based on `app.config`."""
import logging
from logging import StreamHandler, Formatter

from app import config

handler = StreamHandler()
handler.setFormatter(Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
root_logger = logging.getLogger()
root_logger.setLevel(logging.DEBUG if config.DEBUG else logging.INFO)
# Avoid adding duplicate handlers during repeated imports
if not any(isinstance(h, StreamHandler) for h in root_logger.handlers):
    root_logger.addHandler(handler)
