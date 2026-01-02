@echo off

REM Test script for Windows

echo Running tests...

python run.py

if %errorlevel% equ 0 (
    echo TEST PASSED
) else (
    echo TEST FAILED
)