import logging
from pathlib import Path
from typing import Optional

from app.loader import load_orders
from app.analyzer import analyze_orders
from app.formatter import format_report
from app.config import DEBUG

logger = logging.getLogger(__name__)


def run(path: Optional[str] = None) -> int:
    """Load orders, analyze and print a report.

    Returns 0 on success, non-zero on error so callers/CI can detect failures.
    """
    # sensible default: data folder at repository root
    if path is None:
        path = Path(__file__).resolve().parents[1] / "data" / "orders.json"

    try:
        orders = load_orders(str(path))
        result = analyze_orders(orders)
        report = format_report(result)
        print(report)
        return 0
    except Exception as exc:
        # log full traceback for diagnostics, but return a clean exit code
        if DEBUG:
            logger.exception("Failed to generate report")
        else:
            logger.error("Failed to generate report: %s", exc)
        print(f"ERROR: {exc}")
        return 1
