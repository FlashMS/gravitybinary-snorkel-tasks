#!/usr/bin/env bash
set -euo pipefail

# Basic smoke test: ensure solution.py runs without crashing
python3 /task/solution/solution.py < /dev/null

# REQUIRED reward block for Edition 2 tasks
if [ $? -eq 0 ]; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi
