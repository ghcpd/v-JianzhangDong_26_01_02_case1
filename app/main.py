import logging
from typing import Optional
from app.loader import load_orders
from app.analyzer import analyze_orders
from app.formatter import format_report
from app.config import DEBUG

logger = logging.getLogger(__name__)


def run(path: Optional[str] = None) -> str:
    """Run the analysis pipeline and return a formatted report."""
    logging.basicConfig(level=logging.DEBUG if DEBUG else logging.INFO)
    orders_path = path or "data/orders.json"
    orders = load_orders(orders_path)
    result = analyze_orders(orders)
    report = format_report(result)
    logger.info(report)
    return report
