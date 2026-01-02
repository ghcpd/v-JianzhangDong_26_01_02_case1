def analyze_orders(orders):
    total = 0
    count = 0

    for order in orders:
        if order["status"] == "paid":
            total += order["amount"]
            count += 1

    avg = (total / count) if count > 0 else 0

    return {
        "total_paid_amount": total,
        "paid_order_count": count,
        "average_paid_amount": avg
    }
