from typing import Dict, Any


def format_report(result: Dict[str, Any]) -> str:
    """Return a human-readable report string. Amounts are formatted with 2 decimals."""
    paid_count = result.get("paid_order_count", 0)
    total = result.get("total_paid_amount", 0.0)
    avg = result.get("average_paid_amount", 0.0)

    return (
        f"Paid Orders: {paid_count}\n"
        f"Total Amount: {total:.2f}\n"
        f"Average Amount: {avg:.2f}"
    )
