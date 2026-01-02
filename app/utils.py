from typing import Union


def safe_divide(a: Union[int, float], b: Union[int, float]) -> float:
    """Safely divide two numbers, returning 0.0 if division is not possible."""
    try:
        return float(a) / float(b)
    except (ZeroDivisionError, TypeError, ValueError):
        return 0.0
