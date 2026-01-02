from app.loader import load_orders
from app.analyzer import analyze_orders
from app.formatter import format_report

def run():
    orders = load_orders("data/orders.json")
    result = analyze_orders(orders)
    report = format_report(result)
    print(report)
