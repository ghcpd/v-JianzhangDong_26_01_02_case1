from typing import List, Dict, Any
from app.utils import safe_divide

PAID_STATUS = "paid"


def analyze_orders(orders: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Analyze a list of orders and return aggregate paid-order metrics.

    Invalid or malformed order entries are skipped.
    """
    total = 0.0
    count = 0

    if not isinstance(orders, list):
        raise TypeError("orders must be a list")

    for o in orders:
        if not isinstance(o, dict):
            continue
        status = o.get("status")
        amount = o.get("amount")
        if status == PAID_STATUS and isinstance(amount, (int, float)):
            total += float(amount)
            count += 1

    avg = safe_divide(total, count)

    return {
        "total_paid_amount": total,
        "paid_order_count": count,
        "average_paid_amount": avg
    }
