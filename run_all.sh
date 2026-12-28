#!/bin/sh
# Runs the numerical check. Exit code 0 only if it accepts. Needs python3 only.
set -u
cd "$(dirname "$0")" || exit 1
PY="${PYTHON:-python3}"
mkdir -p logs
if "$PY" check_examples.py > logs/check_examples.log 2>&1; then st=0; echo "RUN_ALL: all checks passed"; else st=1; echo "RUN_ALL: FAILURE"; fi
tail -1 logs/check_examples.log
exit $st
