"""End-to-end smoke test against the demo constitution.

Resolves D-Q5 success criterion 1: constitution-inspect on the demo project
must exit 0 with stdout >= 100 chars.
"""
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SRC = REPO / "src"


def test_smoke_run_against_demo_constitution():
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC)
    result = subprocess.run(
        [sys.executable, "-m", "constitution_inspector.cli"],
        capture_output=True,
        text=True,
        cwd=str(REPO),
        env=env,
    )
    assert result.returncode == 0, f"stderr: {result.stderr}"
    assert len(result.stdout) >= 100, f"stdout too short: {len(result.stdout)} chars"
    assert "v1.0.0" in result.stdout


def test_smoke_json_format_round_trip():
    """D-Q5 success criterion 2: --format json output is valid JSON with
    version + principles keys."""
    import json

    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC)
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "constitution_inspector.cli",
            "--format",
            "json",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO),
        env=env,
    )
    assert result.returncode == 0, f"stderr: {result.stderr}"
    data = json.loads(result.stdout)
    assert "version" in data
    assert "principles" in data
    assert data["version"] == "1.0.0"
    assert len(data["principles"]) >= 1
    # At least one principle should be marked non-negotiable (Test-First)
    assert any(p["non_negotiable"] for p in data["principles"])
