"""Application package initialization: lightweight logging setup and exports."""
from .config import DEBUG

import logging

# Basic logging configuration; consumers can reconfigure as needed
logging.basicConfig(
    level=logging.DEBUG if DEBUG else logging.INFO,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
)