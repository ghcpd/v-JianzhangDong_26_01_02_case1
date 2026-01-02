import logging
from app.loader import load_orders
from app.analyzer import analyze_orders
from app.formatter import format_report
from app.config import DATA_PATH

logging.basicConfig(level=logging.INFO)

def run() -> None:
    try:
        logging.info("Loading orders...")
        orders = load_orders(DATA_PATH)
        logging.info(f"Loaded {len(orders)} orders.")
        result = analyze_orders(orders)
        report = format_report(result)
        print(report)
        logging.info("Report generated successfully.")
    except Exception as e:
        logging.error(f"Error: {e}")
        print(f"Error: {e}")
