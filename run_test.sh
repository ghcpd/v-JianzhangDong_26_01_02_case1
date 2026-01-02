#!/usr/bin/env bash
set -euo pipefail

mkdir -p logs
TS=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
echo "[${TS}] Running unit tests..."

python -m unittest discover -v -s tests
RC=$?

TS_END=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
if [ "$RC" -eq 0 ]; then
  echo "[${TS_END}] TEST PASSED"
else
  echo "[${TS_END}] TEST FAILED"
fi

exit $RC
