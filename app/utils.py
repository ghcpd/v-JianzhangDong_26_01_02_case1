from typing import Union

Number = Union[int, float]


def safe_divide(a: Number, b: Number) -> float:
    """Return a / b, or 0.0 if b is zero.

    Raises TypeError for non-numeric inputs. Avoids catching unexpected
    exceptions so bugs aren't silently ignored.
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("safe_divide expects numeric inputs")
    if b == 0:
        return 0.0
    return a / b
