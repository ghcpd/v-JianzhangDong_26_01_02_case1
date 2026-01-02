from app.analyzer import analyze_orders


def test_analyze_orders_basic():
    orders = [{"status": "paid", "amount": 10}, {"status": "unpaid", "amount": 5}, {"status": "paid", "amount": "15"}]
    res = analyze_orders(orders)
    assert res["paid_order_count"] == 2
    assert abs(res["total_paid_amount"] - 25.0) < 1e-6
    assert abs(res["average_paid_amount"] - 12.5) < 1e-6
