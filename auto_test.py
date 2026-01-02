#!/usr/bin/env python3
import os
import platform
import subprocess
from datetime import datetime

LOG_PATH = os.path.join("logs", "test_run.log")


def write_log_header():
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    ts = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(f"Test run at {ts}\n")


def run_script(cmd, shell=False):
    write_log_header()
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, shell=shell)
        out = proc.stdout.decode("utf-8", errors="replace")
        f.write(out)
        if proc.returncode == 0:
            f.write("TEST PASSED\n")
            return True
        else:
            f.write("TEST FAILED\n")
            return False


def is_docker() -> bool:
    # crude detection
    if os.path.exists("/.dockerenv"):
        return True
    return os.getenv("IN_DOCKER", "false").lower() in ("1", "true", "yes")


def main():
    sys_plat = platform.system().lower()
    if is_docker():
        # run the shell-based test
        cmd = ["/bin/bash", "run_test.sh"]
        ok = run_script(cmd)
    elif sys_plat == "windows":
        cmd = ["cmd", "/c", "run_test.bat"]
        ok = run_script(cmd)
    else:
        cmd = ["/bin/bash", "run_test.sh"]
        ok = run_script(cmd)

    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
