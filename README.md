# oswe-mini-m23a2s165 — Technical-debt fixes and test harness

## Overview ✅

This changeset identifies and fixes technical debt in the repository and adds:

- `report.json` — structured list of all technical-debt issues and fixes
- Improved/cleaned source in `app/` (loader, analyzer, formatter, utils, main)
- Unit tests in `tests/` (standard-library `unittest`)
- Environment & test scripts: `requirements.txt`, `Dockerfile`, `setup.sh`, `run_test.sh`, `run_test.bat`
- `auto_test.py` — automatic environment detection + test runner
- `logs/test_run.log` — test run logs (created when tests are executed)


## Setup (Linux/macOS)

1. Create a virtual environment and install dependencies:

   ```bash
   ./setup.sh
   source .venv/bin/activate
   ```

2. Run the test suite:

   ```bash
   ./run_test.sh
   ```


## Setup (Windows)

1. Create and activate a virtual environment (PowerShell):

   ```powershell
   py -3 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Run tests:

   ```powershell
   run_test.bat
   ```


## Docker

Build and run the container (example):

```bash
docker build -t oswe-mini .
docker run --rm oswe-mini
```


## Using auto_test.py 🔧

- Detects OS/container and executes the correct test script.
- Writes output to `logs/test_run.log` and prints `TEST PASSED` / `TEST FAILED`.

Run it with:

```bash
python auto_test.py
```


## Interpreting logs

Open `logs/test_run.log`. Each run contains a timestamped block and a final line with `TEST PASSED` or `TEST FAILED`.


## Files added/changed (short)

- Modified: `app/*.py`, `run.py`
- Added: `tests/`, `run_test.*`, `auto_test.py`, `Dockerfile`, `setup.sh`, `requirements.txt`, `README.md`, `report.json`

