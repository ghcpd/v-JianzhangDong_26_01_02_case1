#!/usr/bin/env bash
set -euo pipefail

# Run unit tests using unittest discovery (explicit tests directory)
python -m unittest discover -s tests -p "test_*.py" -v
