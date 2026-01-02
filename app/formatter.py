from typing import Dict, Any


def format_report(result: Dict[str, Any]) -> str:
    """Return a human-readable report string with consistent numeric formatting."""
    paid = int(result.get("paid_order_count", 0))
    total = float(result.get("total_paid_amount", 0.0))
    avg = float(result.get("average_paid_amount", 0.0))

    return (
        f"Paid Orders: {paid}\n"
        f"Total Amount: {total:.2f}\n"
        f"Average Amount: {avg:.2f}"
    )
