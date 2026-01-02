#!/usr/bin/env bash
set -euo pipefail

echo "Creating virtual environment in .venv (if missing)"
python -m venv .venv
# shellcheck source=/dev/null
. .venv/bin/activate

echo "Installing requirements"
pip install --upgrade pip
pip install -r requirements.txt

echo "Running tests to verify setup"
./run_test.sh

echo "Setup complete."