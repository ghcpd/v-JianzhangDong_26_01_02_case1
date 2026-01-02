"""Simple loader utilities."""
from pathlib import Path
import json
from typing import List, Dict, Any


def load_orders(path: str) -> List[Dict[str, Any]]:
    """Load orders from a JSON file.

    Raises FileNotFoundError when the path does not exist and
    ValueError when the file does not contain a JSON array of orders.
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Orders file not found: {p}")

    with p.open("r", encoding="utf-8") as fh:
        data = json.load(fh)

    if not isinstance(data, list):
        raise ValueError("Orders file must contain a JSON array")

    return data
