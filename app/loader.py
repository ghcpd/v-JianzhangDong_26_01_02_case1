import json
from typing import Any


def load_orders(path: str) -> Any:
    """Load orders from a JSON file and return the parsed data.

    Raises:
        FileNotFoundError: if the path does not exist
        ValueError: if JSON is malformed
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        raise
    except json.JSONDecodeError as e:
        raise ValueError(f"Malformed JSON in {path}: {e}") from e
