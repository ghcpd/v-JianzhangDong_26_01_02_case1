"""Entry point for running the application."""
import argparse
from app.main import run


def _cli():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", help="Path to orders JSON file", default="data/orders.json")
    args = parser.parse_args()
    run(args.data)


if __name__ == "__main__":
    _cli()
