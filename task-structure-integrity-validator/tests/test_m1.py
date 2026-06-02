import io
import shutil
import subprocess
import zipfile
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]


def make_zip_from_dir(src: Path) -> bytes:
    """Create an in‑memory ZIP from a directory."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in src.rglob("*"):
            if path.is_dir():
                continue
            rel = path.relative_to(src).as_posix()
            zf.write(path, rel)
    return buf.getvalue()


def run_solver(zip_bytes: bytes) -> str:
    """Run solution/solve1.sh with ZIP bytes on stdin."""
    proc = subprocess.run(
        ["bash", "solution/solve1.sh"],
        input=zip_bytes,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    return proc.stdout.decode("utf-8").strip()


@pytest.fixture
def base_task(tmp_path: Path) -> Path:
    """Copy the current task into a temp directory for mutation."""
    dst = tmp_path / "task"
    shutil.copytree(ROOT, dst)
    return dst


def test_structure_valid(base_task: Path) -> None:
    """Happy path: the unmodified task should be valid."""
    zip_bytes = make_zip_from_dir(base_task)
    out = run_solver(zip_bytes)
    assert out == "structure_valid"


def test_empty_instruction(base_task: Path) -> None:
    instr = base_task / "instruction.md"
    instr.write_text("", encoding="utf-8")
    zip_bytes = make_zip_from_dir(base_task)
    out = run_solver(zip_bytes)
    assert out == "structure_invalid: empty_instruction"


def test_invalid_task_toml(base_task: Path) -> None:
    toml = base_task / "task.toml"
    toml.write_text("not = [valid", encoding="utf-8")
    zip_bytes = make_zip_from_dir(base_task)
    out = run_solver(zip_bytes)
    assert out == "structure_invalid: invalid_task_toml"


def test_solve1_not_executable(base_task: Path) -> None:
    solve1 = base_task / "solution" / "solve1.sh"
    mode = solve1.stat().st_mode & 0o777
    solve1.chmod(mode & ~0o111)  # remove executable bits
    zip_bytes = make_zip_from_dir(base_task)
    out = run_solver(zip_bytes)
    assert out == "structure_invalid: solve1_not_executable"


def test_no_solution_py(base_task: Path) -> None:
    sol_py = base_task / "solution" / "solution.py"
    sol_py.unlink()
    zip_bytes = make_zip_from_dir(base_task)
    out = run_solver(zip_bytes)
    assert out == "structure_invalid: no_solution_py"


def test_multiple_solution_py(base_task: Path) -> None:
    sol_py = base_task / "solution" / "solution.py"
    extra = base_task / "solution" / "solution_extra.py"
    extra.write_text(sol_py.read_text(encoding="utf-8"), encoding="utf-8")
    zip_bytes = make_zip_from_dir(base_task)
    out = run_solver(zip_bytes)
    assert out == "structure_invalid: multiple_solution_py"


def test_no_test_files(base_task: Path) -> None:
    tests_dir = base_task / "tests"
    for child in tests_dir.iterdir():
        if child.is_file():
            child.unlink()
        else:
            shutil.rmtree(child)
    zip_bytes = make_zip_from_dir(base_task)
    out = run_solver(zip_bytes)
    assert out == "structure_invalid: no_test_files"


def test_forbidden_file_found(base_task: Path) -> None:
    forbidden = base_task / "node_modules"
    forbidden.mkdir()
    (forbidden / "junk.js").write_text("console.log('hi');", encoding="utf-8")
    zip_bytes = make_zip_from_dir(base_task)
    out = run_solver(zip_bytes)
    assert out == "structure_invalid: forbidden_file_found"


def test_nested_zip_found(base_task: Path) -> None:
    nested = base_task / "nested.zip"
    with zipfile.ZipFile(nested, "w") as zf:
        zf.writestr("inner.txt", "hello")
    zip_bytes = make_zip_from_dir(base_task)
    out = run_solver(zip_bytes)
    assert out == "structure_invalid: nested_zip_found"


def test_unexpected_directory(base_task: Path) -> None:
    extra = base_task / "extra_dir"
    extra.mkdir()
    (extra / "file.txt").write_text("extra", encoding="utf-8")
    zip_bytes = make_zip_from_dir(base_task)
    out = run_solver(zip_bytes)
    assert out == "structure_invalid: unexpected_directory"


def test_empty_directory(base_task: Path) -> None:
    empty = base_task / "empty_dir"
    empty.mkdir()
    zip_bytes = make_zip_from_dir(base_task)
    out = run_solver(zip_bytes)
    assert out == "structure_invalid: empty_directory"
