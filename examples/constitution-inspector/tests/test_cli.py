import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SRC = REPO / "src"


def _run_cli(*args, env_extra=None):
    env = os.environ.copy()
    existing = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = f"{SRC}{os.pathsep}{existing}" if existing else str(SRC)
    if env_extra:
        env.update(env_extra)
    return subprocess.run(
        [sys.executable, "-m", "constitution_inspector.cli", *args],
        capture_output=True,
        text=True,
        cwd=str(REPO),
        env=env,
    )


def test_cli_exits_2_with_actionable_message_when_missing(tmp_path):
    target = tmp_path / "nope.md"
    result = _run_cli("--path", str(target))
    assert result.returncode == 2, f"got {result.returncode}, stderr: {result.stderr}"
    assert "Constitution not found" in result.stderr
    assert "nope.md" in result.stderr


def test_cli_exits_0_on_valid_constitution():
    result = _run_cli("--path", str(REPO / ".specify/memory/constitution.md"))
    assert result.returncode == 0, f"stderr: {result.stderr}"
    assert "v1.0.0" in result.stdout
    assert "Test-First" in result.stdout
