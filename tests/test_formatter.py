from app.formatter import format_report


def test_format_report():
    res = {"paid_order_count": 2, "total_paid_amount": 1234.5, "average_paid_amount": 617.25}
    out = format_report(res)
    assert "Paid Orders: 2" in out
    assert "Total Amount:" in out
    assert "Average Amount:" in out
    assert "1,234.50" in out
