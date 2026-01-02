#!/bin/bash

# Test script for Linux/macOS

echo "Running tests..."

python3 run.py

if [ $? -eq 0 ]; then
    echo "TEST PASSED"
else
    echo "TEST FAILED"
fi