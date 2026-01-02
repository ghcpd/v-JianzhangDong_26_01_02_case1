@echo off
REM Test script for Windows
REM Runs all tests and verifies technical debt has been fixed

setlocal enabledelayedexpansion

echo.
echo ====================================
echo Running Tests
echo ====================================

REM Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
)

REM Test 1: Running main application
echo.
echo Test 1: Running main application...
python run.py
if %errorlevel% equ 0 (
    echo OK - Application executed successfully
) else (
    echo FAIL - Application failed
    exit /b 1
)

REM Test 2: Verify loader uses context manager
echo.
echo Test 2: Verifying loader uses context manager...
findstr /M "with open" app\loader.py >nul
if %errorlevel% equ 0 (
    echo OK - Loader uses context manager
) else (
    echo FAIL - Loader does not use context manager
    exit /b 1
)

REM Test 3: Verify safe_divide catches specific exception
echo.
echo Test 3: Verifying exception handling...
findstr /M "except ZeroDivisionError" app\utils.py >nul
if %errorlevel% equ 0 (
    echo OK - Exception handling is specific
) else (
    echo FAIL - Exception handling is not specific
    exit /b 1
)

REM Test 4: Verify no bare except clauses
echo.
echo Test 4: Checking for bare except clauses...
setlocal disabledelayedexpansion
findstr /S "except:" app\*.py >nul 2>&1
if %errorlevel% equ 0 (
    REM Check if it's our specific exception
    findstr /S "except:" app\*.py | findstr /V "except ZeroDivisionError" >nul
    if %errorlevel% equ 0 (
        echo FAIL - Found bare except clauses
        exit /b 1
    ) else (
        echo OK - No bare except clauses found
    )
) else (
    echo OK - No bare except clauses found
)
setlocal enabledelayedexpansion

REM Test 5: Verify variable naming
echo.
echo Test 5: Checking variable naming...
findstr /M "for order in orders" app\analyzer.py >nul
if %errorlevel% equ 0 (
    echo OK - Proper variable naming used
) else (
    echo FAIL - Poor variable naming detected
    exit /b 1
)

REM Test 6: Verify DEBUG is False
echo.
echo Test 6: Verifying DEBUG configuration...
findstr /M "^DEBUG = False" app\config.py >nul
if %errorlevel% equ 0 (
    echo OK - DEBUG is set to False
) else (
    echo FAIL - DEBUG is not False
    exit /b 1
)

REM Test 7: Run Python syntax check
echo.
echo Test 7: Running Python syntax check...
python -m py_compile run.py
if %errorlevel% neq 0 (
    echo FAIL - Syntax errors found
    exit /b 1
)
python -m py_compile app\__init__.py app\analyzer.py app\config.py app\formatter.py app\loader.py app\main.py app\utils.py
if %errorlevel% neq 0 (
    echo FAIL - Syntax errors found
    exit /b 1
)
echo OK - All Python files have valid syntax

echo.
echo ====================================
echo All Tests Passed!
echo ====================================
exit /b 0
