from typing import List, Dict, Any
import logging

from app.utils import safe_divide
from app.config import PAID_STATUS

logger = logging.getLogger(__name__)


def analyze_orders(orders: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Return totals and averages for paid orders.

    - Skips invalid order entries but logs a warning so callers can decide.
    - Uses safe_divide to avoid ZeroDivisionError and to make behavior explicit.
    """
    if not isinstance(orders, list):
        raise TypeError("orders must be a list of order dicts")

    total = 0.0
    count = 0

    for idx, o in enumerate(orders):
        if not isinstance(o, dict):
            logger.warning("Skipping non-dict order at index %s: %r", idx, o)
            continue

        status = o.get("status")
        amount = o.get("amount")

        try:
            amount = float(amount)
        except (TypeError, ValueError):
            logger.warning("Skipping order with invalid amount at index %s: %r", idx, o)
            continue

        if status == PAID_STATUS:
            total += amount
            count += 1

    avg = safe_divide(total, count)

    return {
        "total_paid_amount": total,
        "paid_order_count": count,
        "average_paid_amount": avg,
    }
