from typing import Union


def safe_divide(a: Union[int, float], b: Union[int, float]) -> float:
    """Return a / b; return 0.0 on division by zero or invalid types.

    Only catch expected exceptions (ZeroDivisionError, TypeError).
    """
    try:
        return a / b
    except ZeroDivisionError:
        return 0.0
    except TypeError:
        return 0.0
