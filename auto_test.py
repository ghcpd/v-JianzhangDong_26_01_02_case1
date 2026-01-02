#!/usr/bin/env python3
"""Detect environment, run the platform test script, and log results to logs/test_run.log.

Behavior:
- On Windows runs `run_test.bat`.
- On Linux/macOS runs `run_test.sh`.
- If running inside Docker (heuristic), prefers the shell script.
- Writes full stdout/stderr to logs/test_run.log with timestamps and a final
  status line: TEST PASSED or TEST FAILED.
"""
import os
import platform
import shlex
import shutil
import subprocess
import sys
from datetime import datetime

LOG_PATH = os.path.join("logs", "test_run.log")


def inside_docker() -> bool:
    if os.path.exists("/.dockerenv"):
        return True
    try:
        with open("/proc/1/cgroup", "rt") as f:
            return "docker" in f.read() or "kubepods" in f.read()
    except Exception:
        return False


def choose_script() -> str:
    system = platform.system().lower()
    if system == "windows":
        return "run_test.bat"
    # prefer shell on unix and inside docker
    return "run_test.sh"


def run_script(script: str) -> int:
    cmd = [script] if script.endswith(".bat") else ["/bin/bash", script]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return proc.returncode, proc.stdout


def main() -> int:
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    script = choose_script()
    start = datetime.utcnow().isoformat() + "Z"

    rc, out = run_script(script)

    end = datetime.utcnow().isoformat() + "Z"
    status = "TEST PASSED" if rc == 0 else "TEST FAILED"

    with open(LOG_PATH, "a", encoding="utf-8") as fh:
        fh.write(f"---\nSTART: {start}\nCOMMAND: {shlex.join([script])}\n\n")
        fh.write(out)
        fh.write(f"\nEND: {end}\nSTATUS: {status}\n")

    print(status)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
