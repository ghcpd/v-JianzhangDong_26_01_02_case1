#!/bin/bash

# Test script for Linux/macOS
# Runs all tests and verifies technical debt has been fixed

set -e

echo "===================================="
echo "Running Tests"
echo "===================================="

# Activate virtual environment if it exists
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
fi

# Run the main application
echo ""
echo "Test 1: Running main application..."
python run.py
if [ $? -eq 0 ]; then
    echo "✓ Application executed successfully"
else
    echo "✗ Application failed"
    exit 1
fi

# Test 2: Verify loader uses context manager
echo ""
echo "Test 2: Verifying loader uses context manager..."
if grep -q "with open" app/loader.py; then
    echo "✓ Loader uses context manager"
else
    echo "✗ Loader does not use context manager"
    exit 1
fi

# Test 3: Verify safe_divide catches specific exception
echo ""
echo "Test 3: Verifying exception handling..."
if grep -q "except ZeroDivisionError" app/utils.py; then
    echo "✓ Exception handling is specific"
else
    echo "✗ Exception handling is not specific"
    exit 1
fi

# Test 4: Verify no bare except clauses
echo ""
echo "Test 4: Checking for bare except clauses..."
if grep -r "except:" app/ 2>/dev/null | grep -v "except ZeroDivisionError" > /dev/null 2>&1; then
    echo "✗ Found bare except clauses"
    exit 1
else
    echo "✓ No bare except clauses found"
fi

# Test 5: Verify variable naming
echo ""
echo "Test 5: Checking variable naming..."
if grep -q "for order in orders" app/analyzer.py; then
    echo "✓ Proper variable naming used"
else
    echo "✗ Poor variable naming detected"
    exit 1
fi

# Test 6: Verify DEBUG is False
echo ""
echo "Test 6: Verifying DEBUG configuration..."
if grep -q "^DEBUG = False" app/config.py; then
    echo "✓ DEBUG is set to False"
else
    echo "✗ DEBUG is not False"
    exit 1
fi

# Test 7: Run Python syntax check
echo ""
echo "Test 7: Running Python syntax check..."
python -m py_compile run.py app/*.py
if [ $? -eq 0 ]; then
    echo "✓ All Python files have valid syntax"
else
    echo "✗ Syntax errors found"
    exit 1
fi

echo ""
echo "===================================="
echo "All Tests Passed!"
echo "===================================="
exit 0
