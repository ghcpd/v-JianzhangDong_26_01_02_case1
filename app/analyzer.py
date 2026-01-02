from typing import List, Dict, Any


def analyze_orders(orders: List[Dict[str, Any]]) -> Dict[str, Any]:
    total = 0.0
    count = 0

    for o in orders:
        try:
            if str(o.get("status", "")).lower() == "paid":
                total += float(o.get("amount", 0))
                count += 1
        except (ValueError, TypeError):
            # skip malformed entries
            continue

    avg = total / count if count > 0 else 0.0

    return {
        "total_paid_amount": total,
        "paid_order_count": count,
        "average_paid_amount": avg
    }
