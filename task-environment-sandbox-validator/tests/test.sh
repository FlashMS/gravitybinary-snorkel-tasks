#!/bin/bash
set -e

# Run Python tests with required -rA flag
python3 -m pytest -rA

# Harbor reward block
if [ $? -eq 0 ]; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi