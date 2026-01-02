def analyze_orders(orders):
    total = 0
    count = 0

    for o in orders:
        if o["status"] == "paid":
            total += o["amount"]
            count += 1

    avg = total / count if count > 0 else 0

    return {
        "total_paid_amount": total,
        "paid_order_count": count,
        "average_paid_amount": avg
    }
