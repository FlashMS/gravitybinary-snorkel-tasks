# Task Part 1 — Structure Validator

You are given a ZIP archive on **stdin**.  
This ZIP represents a candidate Harbor/TerminalBench task.  
Your job is to **inspect the ZIP structure** and decide whether it is valid.

Your program must print **exactly one line** to stdout in one of these forms:

- `structure_valid`  
- `structure_invalid: error_code1, error_code2, ...`

Error codes must be:

- all lowercase  
- comma‑separated  
- sorted in **alphabetical order**  
- with a single space after each comma

Example:

- Valid archive:  
  `structure_valid`

- Invalid archive with two issues:  
  `structure_invalid: empty_instruction, no_test_files`

---

## Expected directory layout

A valid archive represents a single‑milestone task with this **top‑level structure**:

- `instruction.md` — main task description for the agent  
- `milestone_1.md` — milestone specification  
- `task.toml` — task metadata  
- `model_output.txt` — file where the agent’s answer may be stored  
- `environment/` — Docker build context for the task  
- `solution/` — reference (oracle) solution and entrypoint script  
- `tests/` — automated tests for the task

Other top‑level files or directories are **not allowed**.

---

## Validation rules and error codes

You must inspect the ZIP and compute the following **10 error conditions**.  
If **none** of them apply, output `structure_valid`.  
If **one or more** apply, output:

`structure_invalid: error_code1, error_code2, ...`

The error codes are:

1. **`empty_instruction`**  
   - `instruction.md` exists but is **empty** or only whitespace.

2. **`invalid_task_toml`**  
   - `task.toml` is missing, unreadable, or not valid TOML.

3. **`solve1_not_executable`**  
   - `solution/solve1.sh` exists but is **not executable** in the ZIP metadata.

4. **`no_solution_py`**  
   - `solution/solution.py` is missing.

5. **`multiple_solution_py`**  
   - More than one `solution*.py` file is present in `solution/`  
     (for example `solution.py` and `solution_backup.py`).

6. **`no_test_files`**  
   - `tests/` exists but contains **no test files**  
     (e.g., no `test.sh`, no `test_*.py`, etc.).

7. **`forbidden_file_found`**  
   - The archive contains any obviously forbidden paths, such as:
     - `.git/`
     - `node_modules/`
     - `__pycache__/`
     - `.pytest_cache/`
     - `.mypy_cache/`
     - `.ruff_cache/`
     - `.ipynb_checkpoints/`

8. **`nested_zip_found`**  
   - The archive contains another `.zip` file anywhere inside it.

9. **`unexpected_directory`**  
   - Any top‑level directory other than:
     - `environment/`, `solution/`, `tests/`

10. **`empty_directory`**  
    - Any directory in the archive that contains **no files at all**.

---

## Behavior summary

1. **Read** the ZIP archive from stdin.  
2. **Inspect** its contents and compute all applicable error codes.  
3. If **no errors** are found, print:  
   `structure_valid`  
4. If **one or more errors** are found, print:  
   `structure_invalid: error_code1, error_code2, ...`  
   where the error codes are sorted alphabetically.

Your implementation must **derive** these results by actually inspecting the ZIP;  
it must not hard‑code answers for specific archives.
