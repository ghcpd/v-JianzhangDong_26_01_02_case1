"""Automatic test runner that detects the environment and executes the appropriate test script.

Logs are written to logs/test_run.log and include a timestamp and final TEST PASSED/TEST FAILED line.
"""
import os
import platform
import subprocess
from datetime import datetime

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "test_run.log")


def ensure_logs_dir():
    os.makedirs(LOG_DIR, exist_ok=True)


def is_docker() -> bool:
    # common heuristic
    return os.path.exists("/.dockerenv") or os.environ.get("CI", "") == "true"


def run_script(cmd, shell=False):
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, shell=shell)
    return proc.returncode, proc.stdout.decode(errors="replace")


def main():
    ensure_logs_dir()
    ts = datetime.utcnow().isoformat() + "Z"

    if platform.system() == "Windows":
        cmd = ["cmd", "/c", "run_test.bat"]
    else:
        cmd = ["/bin/bash", "run_test.sh"]

    rc, output = run_script(cmd)

    with open(LOG_FILE, "a", encoding="utf-8") as fh:
        fh.write(f"[{ts}] START TEST RUN\n")
        fh.write(output)
        status = "TEST PASSED" if rc == 0 else "TEST FAILED"
        fh.write(f"[{ts}] {status}\n")

    print(output)
    print(status)
    return rc == 0


if __name__ == "__main__":
    success = main()
    exit(0 if success else 2)
