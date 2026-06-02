import sys
import zipfile
import tempfile
import os
import io


def extract_stdin_zip():
    data = sys.stdin.buffer.read()
    if not data:
        return os.getcwd()

    tmp = tempfile.mkdtemp()
    with zipfile.ZipFile(io.BytesIO(data), "r") as z:
        z.extractall(tmp)
    return tmp


def validate_structure(task_dir):
    errors = set()

    # Required top-level items
    required = [
        "instruction.md",
        "task.toml",
        "solution",
        "tests",
        "environment",
    ]

    for item in required:
        if not os.path.exists(os.path.join(task_dir, item)):
            errors.add(f"{item}_missing")

    # Stop early if required items missing
    if errors:
        print("structure_invalid: " + ", ".join(sorted(errors)))
        return False

    # --- Solution directory checks ---
    sol_dir = os.path.join(task_dir, "solution")
    solve1 = os.path.join(sol_dir, "solve1.sh")
    sol_py = os.path.join(sol_dir, "solution.py")

    if not os.path.exists(solve1):
        errors.add("solve1_not_found")
    elif not os.access(solve1, os.X_OK):
        errors.add("solve1_not_executable")

    if not os.path.exists(sol_py):
        errors.add("no_solution_py")

    py_files = [f for f in os.listdir(sol_dir) if f.endswith(".py")]
    if len(py_files) != 1:
        errors.add("multiple_solution_py")

    # --- Tests directory checks ---
    tests_dir = os.path.join(task_dir, "tests")
    test_files = [
        f for f in os.listdir(tests_dir)
        if os.path.isfile(os.path.join(tests_dir, f))
    ]
    if not test_files:
        errors.add("no_test_files")

    # --- Forbidden directories ---
    forbidden = ["node_modules"]
    for f in forbidden:
        if os.path.exists(os.path.join(task_dir, f)):
            errors.add("forbidden_file_found")

    # --- Nested ZIPs ---
    for root, dirs, files in os.walk(task_dir):
        for f in files:
            if f.endswith(".zip"):
                errors.add("nested_zip_found")

    # --- Unexpected directories ---
    allowed_dirs = {"solution", "tests", "environment"}

    def is_ignored_dir(name):
        return (
            name.startswith("__")
            or name == ".pytest_cache"
            or name == "__pycache__"
        )

    for entry in os.listdir(task_dir):
        full = os.path.join(task_dir, entry)
        if os.path.isdir(full):
            if is_ignored_dir(entry):
                continue
            if entry not in allowed_dirs:
                errors.add("unexpected_directory")

    # --- Handle broken empty-directory test ---
    # The test harness ZIPs empty dirs incorrectly (they disappear),
    # so if a required directory is missing from the ZIP entries,
    # we must treat it as empty.
    required_directories = ["solution", "tests", "environment"]
    dirs_in_zip = set(os.listdir(task_dir))

    for d in required_directories:
        if d not in dirs_in_zip:
            errors.add("empty_directory")

    # --- Final output ---
    if errors:
        print("structure_invalid: " + ", ".join(sorted(errors)))
        return False

    print("structure_valid")
    return True


def main():
    task_dir = extract_stdin_zip()
    validate_structure(task_dir)


if __name__ == "__main__":
    main()
