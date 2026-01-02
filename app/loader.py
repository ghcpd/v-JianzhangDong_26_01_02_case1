from pathlib import Path
import json
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


def load_orders(path: str) -> List[Dict[str, Any]]:
    """Load orders from a JSON file.

    - Uses a context manager to ensure the file is closed.
    - Validates that the top-level JSON value is a list.
    - Raises FileNotFoundError / json.JSONDecodeError for callers to handle.
    """
    p = Path(path)
    if not p.exists():
        logger.error("Orders file not found: %s", path)
        raise FileNotFoundError(path)

    with p.open("r", encoding="utf-8") as fh:
        data = json.load(fh)

    if not isinstance(data, list):
        raise ValueError("orders JSON must be an array of order objects")

    return data
