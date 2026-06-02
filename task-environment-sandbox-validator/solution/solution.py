import sys
import io
import zipfile

def main():
    data = sys.stdin.buffer.read()
    errors = []

    try:
        mem = io.BytesIO(data)
        with zipfile.ZipFile(mem, "r") as z:
            names = z.namelist()

            # Required files
            if "instruction.md" not in names:
                errors.append("missing_instruction")
            if "task.toml" not in names:
                errors.append("missing_task_toml")
            if "model_output.txt" not in names:
                errors.append("missing_model_output")

            # Required directories
            if not any(n.startswith("solution/") for n in names):
                errors.append("missing_solution_dir")
            if not any(n.startswith("tests/") for n in names):
                errors.append("missing_tests_dir")

            # solution/ must contain at least one .py
            if not any(n.startswith("solution/") and n.endswith(".py") for n in names):
                errors.append("empty_solution_dir")

            # tests/ must contain at least one test file
            if not any(n.startswith("tests/") and (n.endswith(".sh") or n.endswith(".py")) for n in names):
                errors.append("empty_tests_dir")

            # model_output.txt must not be empty
            if "model_output.txt" in names:
                if z.getinfo("model_output.txt").file_size == 0:
                    errors.append("empty_model_output")

    except Exception:
        errors.append("zip_read_error")

    if errors:
        print("environment_invalid: " + ", ".join(errors))
    else:
        print("environment_valid")


if __name__ == "__main__":
    main()
