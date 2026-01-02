from pathlib import Path
import logging
from typing import Optional

from app.loader import load_orders
from app.analyzer import analyze_orders
from app.formatter import format_report
# configure logging early
from app import logging_config  # noqa: F401

logger = logging.getLogger(__name__)


def run(path: Optional[str] = None) -> str:
    """Load orders from `path` (defaults to data/orders.json), analyze and return formatted report.

    Raises exceptions from the underlying loader/analyzer when appropriate.
    """
    orders_path = path or str(Path("data") / "orders.json")
    logger.debug("Loading orders from %s", orders_path)
    orders = load_orders(orders_path)
    result = analyze_orders(orders)
    report = format_report(result)
    print(report)
    return report
