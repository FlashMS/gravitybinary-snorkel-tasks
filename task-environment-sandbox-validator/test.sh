#!/bin/bash
set -e

TMP_ZIP="tmp_env.zip"
rm -f "$TMP_ZIP"

# Build the ZIP in the current directory
zip -r "$TMP_ZIP" instruction.md task.toml model_output.txt solution tests > /dev/null

# Run the solution with the ZIP piped into stdin
OUTPUT=$(python3 solution/solution.py < "$TMP_ZIP")

EXPECTED="environment_valid"

if [ "$OUTPUT" = "$EXPECTED" ]; then
    echo 1 > /logs/verifier/reward.txt
    exit 0
else
    echo 0 > /logs/verifier/reward.txt
    exit 1
fi
