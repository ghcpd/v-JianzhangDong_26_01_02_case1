from typing import List, Dict, Any

def analyze_orders(orders: List[Dict[str, Any]]) -> Dict[str, float]:
    if not isinstance(orders, list):
        raise ValueError("Orders must be a list")
    
    total = 0.0
    count = 0

    for o in orders:
        if not isinstance(o, dict):
            continue
        if o.get("status") == "paid":
            amount = o.get("amount", 0)
            if isinstance(amount, (int, float)):
                total += amount
                count += 1

    avg = total / count if count > 0 else 0.0

    return {
        "total_paid_amount": total,
        "paid_order_count": count,
        "average_paid_amount": avg
    }
