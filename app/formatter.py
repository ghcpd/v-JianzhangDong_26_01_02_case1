def format_report(result: dict) -> str:
    return (
        f"Paid Orders: {result['paid_order_count']}\n"
        f"Total Amount: {result['total_paid_amount']:,.2f}\n"
        f"Average Amount: {result['average_paid_amount']:,.2f}"
    )
