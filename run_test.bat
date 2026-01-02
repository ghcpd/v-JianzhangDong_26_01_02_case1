@echo off
if not exist logs mkdir logs
echo Running unit tests...
python -m unittest discover -v -s tests
if %ERRORLEVEL%==0 (
  echo %DATE% %TIME% TEST PASSED
  exit /B 0
) else (
  echo %DATE% %TIME% TEST FAILED
  exit /B 1
)
