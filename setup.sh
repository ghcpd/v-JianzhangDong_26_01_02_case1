#!/bin/bash

# Setup script for Linux/macOS

echo "Setting up the environment..."

# Install Python if not present
if ! command -v python3 &> /dev/null; then
    echo "Python3 not found. Please install Python3."
    exit 1
fi

# Install dependencies
pip3 install -r requirements.txt

echo "Setup complete."