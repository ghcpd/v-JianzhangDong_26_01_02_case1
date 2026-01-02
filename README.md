# Project Overview

This repository contains a small app that analyzes order data and produces a report. The automated changes in this branch address technical debt, add tests, and provide reproducible environment scripts.

## Files added or modified

- `report.json` — Structured list of identified technical debt issues and proposed fixes.
- `app/loader.py`, `app/utils.py`, `app/main.py`, `app/analyzer.py`, `app/formatter.py`, `app/config.py`, `run.py` — Code fixes for resource handling, error handling, logging, typing, and input validation.
- `tests/` — Pytest tests for loader, analyzer, formatter, utils, and main.
- `requirements.txt` — Project requirements (pytest).
- `run_test.sh` — Linux/macOS test runner that writes to `logs/test_run.log` and exits with appropriate code.
- `run_test.bat` — Windows test runner that writes to `logs\test_run.log` and exits with appropriate code.
- `auto_test.py` — Script that detects environment and runs the appropriate test script, appending logs to `logs/test_run.log` and adding a final TEST PASSED / TEST FAILED line.
- `setup.sh` — Helper script to create a virtualenv and install requirements.
- `Dockerfile` — Lightweight image to run tests.
- `logs/` — Directory for test logs (created at runtime).

## Setup

Linux/macOS:

1. Create and activate a virtualenv:

   bash setup.sh

2. Activate the virtualenv:

   source .venv/bin/activate

3. Run tests locally:

   bash run_test.sh

Windows:

1. Install dependencies into your Python environment (e.g., `python -m pip install -r requirements.txt`).
2. Run tests:

   run_test.bat

## Using `auto_test.py`

`auto_test.py` detects the environment (Windows / Linux / Docker) and runs the corresponding test script. All output is appended to `logs/test_run.log` and the file includes a timestamp and a final line that is either `TEST PASSED` or `TEST FAILED`.

Run it with:

    python auto_test.py

The script exits with non-zero status when tests fail.

## Interpreting logs

- `logs/test_run.log` contains the timestamp of the run, the raw test output, and a final line: either `TEST PASSED` or `TEST FAILED`.

## Notes

- Environment variables:
  - `APP_DEBUG` can be set to `true` / `1` to enable debug logging.
  - `APP_TIMEZONE` can be used to override the timezone used by the application (default: `UTC`).

If you want, I can run the tests now and attach the log output.``