# Identify Code Format

## Specification

Your program must read a short code snippet from standard input and output exactly one of the following strings:

- json
- python
- csharp
- unknown

Your solution must be implemented in:

solution/solution.py

The classification rules:

- Output "json" if the input is clearly JSON-like (object or array syntax).
- Output "python" if the input is clearly Python code.
- Output "csharp" if the input is clearly C# code.
- Output "unknown" if none of the above categories match.

## Examples

1. Input:
{"name": "Todd"}
Output:
json

2. Input:
def x():
    pass
Output:
python

3. Input:
using System;
Output:
csharp

4. Input:
print('hello');
Output:
unknown
