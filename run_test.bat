@echo off
if not exist logs mkdir logs
for /f "usebackq" %%i in (`powershell -NoProfile -Command "Get-Date -Format o"`) do set TS=%%i
echo Test run at %TS%> logs\test_run.log
pytest -q >> logs\test_run.log 2>&1
if %ERRORLEVEL% EQU 0 (
  echo TEST PASSED >> logs\test_run.log
  exit /b 0
) else (
  echo TEST FAILED >> logs\test_run.log
  exit /b %ERRORLEVEL%
)
