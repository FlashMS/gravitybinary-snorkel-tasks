import io
import zipfile
import subprocess

def run_zip(zbytes: bytes) -> str:
    p = subprocess.Popen(
        ["python3", "solution/solution.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    out, _ = p.communicate(zbytes)
    return out.decode().strip()


def test_environment_valid(monkeypatch):
    mem = io.BytesIO()
    with zipfile.ZipFile(mem, "w") as z:
        z.writestr("instruction.md", "ok")
        z.writestr("task.toml", "version = '2.0'")
        z.writestr("model_output.txt", "hi")
        z.writestr("solution/solution.py", "print('x')")
        z.writestr("tests/test.sh", "echo hi")

    mem.seek(0)
    result = run_zip(mem.getvalue())
    assert result == "environment_valid"
def test_missing_instruction(monkeypatch):
    mem = io.BytesIO()
    with zipfile.ZipFile(mem, "w") as z:
        z.writestr("task.toml", "version = '2.0'")
        z.writestr("model_output.txt", "hi")
        z.writestr("solution/solution.py", "print('x')")
        z.writestr("tests/test.sh", "echo hi")

    mem.seek(0)
    result = run_zip(mem.getvalue())
    assert result.startswith("environment_invalid:")
    assert "missing_instruction" in result


def test_missing_task_toml(monkeypatch):
    mem = io.BytesIO()
    with zipfile.ZipFile(mem, "w") as z:
        z.writestr("instruction.md", "ok")
        z.writestr("model_output.txt", "hi")
        z.writestr("solution/solution.py", "print('x')")
        z.writestr("tests/test.sh", "echo hi")

    mem.seek(0)
    result = run_zip(mem.getvalue())
    assert result.startswith("environment_invalid:")
    assert "missing_task_toml" in result


def test_missing_model_output(monkeypatch):
    mem = io.BytesIO()
    with zipfile.ZipFile(mem, "w") as z:
        z.writestr("instruction.md", "ok")
        z.writestr("task.toml", "version = '2.0'")
        z.writestr("solution/solution.py", "print('x')")
        z.writestr("tests/test.sh", "echo hi")

    mem.seek(0)
    result = run_zip(mem.getvalue())
    assert result.startswith("environment_invalid:")
    assert "missing_model_output" in result


def test_empty_model_output(monkeypatch):
    mem = io.BytesIO()
    with zipfile.ZipFile(mem, "w") as z:
        z.writestr("instruction.md", "ok")
        z.writestr("task.toml", "version = '2.0'")
        z.writestr("model_output.txt", "")
        z.writestr("solution/solution.py", "print('x')")
        z.writestr("tests/test.sh", "echo hi")

    mem.seek(0)
    result = run_zip(mem.getvalue())
    assert result.startswith("environment_invalid:")
    assert "empty_model_output" in result


def test_missing_solution_dir(monkeypatch):
    mem = io.BytesIO()
    with zipfile.ZipFile(mem, "w") as z:
        z.writestr("instruction.md", "ok")
        z.writestr("task.toml", "version = '2.0'")
        z.writestr("model_output.txt", "hi")
        z.writestr("tests/test.sh", "echo hi")

    mem.seek(0)
    result = run_zip(mem.getvalue())
    assert result.startswith("environment_invalid:")
    assert "missing_solution_dir" in result


def test_empty_solution_dir(monkeypatch):
    mem = io.BytesIO()
    with zipfile.ZipFile(mem, "w") as z:
        z.writestr("instruction.md", "ok")
        z.writestr("task.toml", "version = '2.0'")
        z.writestr("model_output.txt", "hi")
        z.writestr("solution/", "")
        z.writestr("tests/test.sh", "echo hi")

    mem.seek(0)
    result = run_zip(mem.getvalue())
    assert result.startswith("environment_invalid:")
    assert "empty_solution_dir" in result


def test_missing_tests_dir(monkeypatch):
    mem = io.BytesIO()
    with zipfile.ZipFile(mem, "w") as z:
        z.writestr("instruction.md", "ok")
        z.writestr("task.toml", "version = '2.0'")
        z.writestr("model_output.txt", "hi")
        z.writestr("solution/solution.py", "print('x')")

    mem.seek(0)
    result = run_zip(mem.getvalue())
    assert result.startswith("environment_invalid:")
    assert "missing_tests_dir" in result


def test_empty_tests_dir(monkeypatch):
    mem = io.BytesIO()
    with zipfile.ZipFile(mem, "w") as z:
        z.writestr("instruction.md", "ok")
        z.writestr("task.toml", "version = '2.0'")
        z.writestr("model_output.txt", "hi")
        z.writestr("solution/solution.py", "print('x')")
        z.writestr("tests/", "")

    mem.seek(0)
    result = run_zip(mem.getvalue())
    assert result.startswith("environment_invalid:")
    assert "empty_tests_dir" in result

