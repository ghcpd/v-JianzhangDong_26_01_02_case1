# Order Analysis Project

This project analyzes order data from a JSON file and generates a report on paid orders.

## Generated Files

- `report.json`: JSON file containing identified technical debt issues and their fixes.
- `requirements.txt`: Python dependencies.
- `Dockerfile`: Docker configuration for containerized deployment.
- `setup.sh`: Setup script for Linux/macOS environments.
- `run_test.sh`: Test script for Linux/macOS.
- `run_test.bat`: Test script for Windows.
- `auto_test.py`: Automatic test runner that detects the environment and runs appropriate tests.
- `logs/test_run.log`: Log file for test runs.

## Environment Setup

### Linux/macOS
1. Run `./setup.sh` to install dependencies.
2. Ensure Python 3.9+ is installed.

### Windows
1. Install Python 3.9+ from python.org.
2. Run `pip install -r requirements.txt`.

### Docker
1. Build the image: `docker build -t order-analysis .`
2. Run the container: `docker run order-analysis`

## Running Tests

### Manual Testing
- **Linux/macOS**: `./run_test.sh`
- **Windows**: `run_test.bat`

### Automatic Testing
Run `python auto_test.py` to automatically detect the environment and execute the appropriate test script. The script will:
- Detect the current platform (Windows, Linux/macOS, or Docker).
- Run the corresponding test script.
- Log all output to `logs/test_run.log` with timestamps.
- Append a final status line: `TEST PASSED` or `TEST FAILED` based on the exit code.

## Checking Logs
View `logs/test_run.log` to see detailed test output. The log includes timestamps and the final test status. A `TEST PASSED` indicates all tests succeeded, while `TEST FAILED` indicates failures.