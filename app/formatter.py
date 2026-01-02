from typing import Dict

def format_report(result: Dict[str, float]) -> str:
    return (
        f"Paid Orders: {result['paid_order_count']}\n"
        f"Total Amount: {result['total_paid_amount']}\n"
        f"Average Amount: {result['average_paid_amount']}"
    )
