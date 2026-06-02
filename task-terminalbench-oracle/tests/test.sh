#!/bin/bash

# Run all tests and track failure manually
pass=true

# Test 1: JSON object
output=$(python3 solution/solution.py <<< '{"a": 1}')
if [[ "$output" != "json" ]]; then
    pass=false
fi

# Test 2: Python function
output=$(python3 solution/solution.py <<< "def foo(): pass")
if [[ "$output" != "python" ]]; then
    pass=false
fi

# Test 3: C# using directive
output=$(python3 solution/solution.py <<< "using System;")
if [[ "$output" != "csharp" ]]; then
    pass=false
fi

# Test 4: Unknown (JavaScript snippet)
output=$(python3 solution/solution.py <<< "console.log('hi');")
if [[ "$output" != "unknown" ]]; then
    pass=false
fi

# Set exit code based on pass/fail
if $pass; then
    exit 0
else
    exit 1
fi

# === REQUIRED CANONICAL REWARD BLOCK (must be last) ===
if [ $? -eq 0 ]; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi