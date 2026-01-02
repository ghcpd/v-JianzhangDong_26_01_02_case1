@echo off
REM Run unit tests on Windows (explicit tests directory)
python -m unittest discover -s tests -p "test_*.py" -v
if %errorlevel% neq 0 (
  exit /b %errorlevel%
)
exit /b 0
