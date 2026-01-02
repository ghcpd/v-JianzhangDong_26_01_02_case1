#!/usr/bin/env bash
set -e
mkdir -p logs
TS=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
echo "Test run at $TS" > logs/test_run.log
# Run pytest and capture exit code
pytest -q 2>&1 | tee -a logs/test_run.log
rc=${PIPESTATUS[0]}
if [ $rc -eq 0 ]; then
  echo "TEST PASSED" | tee -a logs/test_run.log
  exit 0
else
  echo "TEST FAILED" | tee -a logs/test_run.log
  exit $rc
fi
