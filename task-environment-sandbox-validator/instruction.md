# Environment Validation Task

Your goal is to build a small Python program that analyzes a ZIP archive and
determines whether it contains the required files and directories for a valid
task environment.

The program will read a ZIP archive from standard input and inspect its
contents. It should verify that the archive includes the expected files and
folders, and that certain files are not empty.

## Requirements

Your program must:

1. Read a ZIP archive from standard input.
2. Check that the archive contains the following top‑level files:
   - `instruction.md`
   - `task.toml`
   - `model_output.txt`
3. Check that the archive contains the following directories:
   - `solution/`
   - `tests/`
4. Ensure that the `solution/` directory contains at least one Python file.
5. Ensure that the `tests/` directory contains at least one test file
   (`.sh` or `.py`).
6. Ensure that `model_output.txt` is present and not empty.
7. Print `environment_valid` if all requirements are met.
8. Otherwise, print `environment_invalid: ...` followed by a comma‑separated
   list of the issues found.

## Input

A ZIP archive provided via standard input.

## Output

A single line indicating whether the environment is valid or invalid.

## Output Format and Error Tokens

Your program must be written to the file: solution/solution.py

If the environment is invalid, your program must output:

environment_invalid: <comma-separated list of error tokens>

The valid error tokens are exactly:

- missing_instruction
- missing_task_toml
- missing_model_output
- empty_model_output
- missing_solution_dir
- empty_solution_dir
- missing_tests_dir
- empty_tests_dir
