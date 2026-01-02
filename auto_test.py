#!/usr/bin/env python3
"""
Auto Test Script
Detects the current environment and runs appropriate test scripts
Logs results to logs/test_run.log
"""

import os
import sys
import platform
import subprocess
import logging
from datetime import datetime
from pathlib import Path


def setup_logger():
    """Setup logging configuration"""
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    
    log_file = logs_dir / "test_run.log"
    
    logger = logging.getLogger("auto_test")
    logger.setLevel(logging.DEBUG)
    
    # File handler
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.DEBUG)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger, log_file


def detect_environment():
    """Detect the current operating system and environment"""
    system = platform.system()
    
    if system == "Windows":
        return "windows"
    elif system == "Darwin":
        return "macos"
    elif system == "Linux":
        # Check if running in Docker
        if Path("/.dockerenv").exists() or Path("/run/.dockerenv").exists():
            return "docker"
        return "linux"
    else:
        return "unknown"


def run_tests_windows(logger):
    """Run tests on Windows using run_test.bat"""
    logger.info("Detected Windows environment")
    logger.info("Running tests using run_test.bat...")
    
    try:
        result = subprocess.run(
            ["run_test.bat"],
            capture_output=True,
            text=True,
            shell=True
        )
        
        logger.debug("STDOUT:\n" + result.stdout)
        if result.stderr:
            logger.debug("STDERR:\n" + result.stderr)
        
        return result.returncode == 0
    except Exception as e:
        logger.error(f"Error running tests: {e}")
        return False


def run_tests_unix(logger):
    """Run tests on Unix-like systems using run_test.sh"""
    logger.info("Detected Unix-like environment (Linux/macOS)")
    logger.info("Running tests using run_test.sh...")
    
    try:
        # Make script executable
        os.chmod("run_test.sh", 0o755)
        
        result = subprocess.run(
            ["bash", "run_test.sh"],
            capture_output=True,
            text=True
        )
        
        logger.debug("STDOUT:\n" + result.stdout)
        if result.stderr:
            logger.debug("STDERR:\n" + result.stderr)
        
        return result.returncode == 0
    except Exception as e:
        logger.error(f"Error running tests: {e}")
        return False


def run_tests_docker(logger):
    """Run tests in Docker environment"""
    logger.info("Detected Docker environment")
    logger.info("Running tests using run_test.sh...")
    
    try:
        # Make script executable
        os.chmod("run_test.sh", 0o755)
        
        result = subprocess.run(
            ["bash", "run_test.sh"],
            capture_output=True,
            text=True
        )
        
        logger.debug("STDOUT:\n" + result.stdout)
        if result.stderr:
            logger.debug("STDERR:\n" + result.stderr)
        
        return result.returncode == 0
    except Exception as e:
        logger.error(f"Error running tests: {e}")
        return False


def main():
    """Main entry point"""
    # Setup logging
    logger, log_file = setup_logger()
    
    logger.info("=" * 50)
    logger.info("Auto Test Script Started")
    logger.info(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 50)
    
    # Detect environment
    environment = detect_environment()
    logger.info(f"Detected environment: {environment}")
    
    # Run appropriate tests
    success = False
    if environment == "windows":
        success = run_tests_windows(logger)
    elif environment in ["linux", "docker", "macos"]:
        success = run_tests_unix(logger) if environment != "docker" else run_tests_docker(logger)
    else:
        logger.error(f"Unknown environment: {environment}")
        success = False
    
    # Log final status
    logger.info("=" * 50)
    if success:
        status_message = "TEST PASSED"
        logger.info(status_message)
    else:
        status_message = "TEST FAILED"
        logger.error(status_message)
    
    logger.info(f"Log file saved to: {log_file}")
    logger.info("=" * 50)
    
    # Print final status to console as well
    print("\n" + "=" * 50)
    print(status_message)
    print("=" * 50)
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
