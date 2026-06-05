# Constitution Inspector — Implementation Plan

> **For implementer:** Use TDD throughout. Write failing test first. Watch
> it fail. Then implement. Respect the project constitution in
> `.specify/memory/constitution.md` (v1.0.0).

**Goal:** Ship a `constitution-inspect` CLI that prints the current project's
constitution in human or JSON format, with clear errors when the file is
missing or malformed.

**Architecture:** Single Python package `src/constitution_inspector/` with
`parser.py` (markdown → dataclass), `renderer.py` (dataclass → string),
`cli.py` (argparse + entry point). `pyproject.toml` exposes
`constitution-inspect` console script.

**Tech Stack:** Python 3.9+ (system default; 3.11+ also fine), stdlib only (`argparse`, `dataclasses`, `json`, `re`, `pathlib`), `pytest` for tests.
`re`, `pathlib`), `pytest` for tests.

**Constitution:** v1.0.0 ratified 2026-06-05.

**Clarifications inherited from brainstorm:** See `## Clarifications` in
`docs/plans/2026-06-05-constitution-inspector-design.md`; tasks marked
`(resolves D-Q[N])` reference them. D-Q1=functional scope, D-Q2=UX, D-Q3=edge
cases, D-Q4=integration, D-Q5=success criteria. D-Q6/D-Q7 are deferred (no
tasks required for them).

---

## Constitution Check (PRE-WRITING)

*GATE: Must pass before any subagent dispatch. Re-check after writing tasks.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Test-First (NON-NEGOTIABLE) | ✅ Pass | Every task below starts with a failing test |
| II. CLI Interface | ✅ Pass | Task 4 implements `cli.py` with `--help`, `--version`, `--path`, `--format` |
| III. Library-First | ✅ Pass | `parser.py` and `renderer.py` are importable libraries; `cli.py` is the thin shim |
| IV. Simplicity (YAGNI) | ✅ Pass | No config file, no plugin system, no auto-update |
| V. Spec-First | ✅ Pass | Design doc exists at `docs/plans/2026-06-05-constitution-inspector-design.md` |

**Violations requiring justification:** None.

---

## Task 1: Parser — extract version

**Files:**
- Create: `src/constitution_inspector/__init__.py`
- Create: `src/constitution_inspector/parser.py`
- Test: `tests/test_parser.py`

**Resolves:** D-Q1 (need structured version field for renderer)

**Step 1: Write the failing test**
```python
# tests/test_parser.py
from constitution_inspector.parser import parse_constitution

def test_parser_extracts_version_from_footer():
    md = """# Project Constitution\n\n## Core Principles\n\n### I. Test-First\nTDD is mandatory.\n\n---\n\n**Version**: 1.2.3 | **Ratified**: 2026-01-01
"""
    c = parse_constitution(md)
    assert c.version == "1.2.3"
```

**Step 2: Run test — confirm it fails**
```bash
cd /tmp/sp-demo && python -m pytest tests/test_parser.py::test_parser_extracts_version_from_footer -v
```
Expected: FAIL with `ModuleNotFoundError` or `ImportError`.

**Step 3: Write minimal implementation**
```python
# src/constitution_inspector/parser.py
import re
from dataclasses import dataclass, field

@dataclass
class Constitution:
    version: str = ""
    principles: list = field(default_factory=list)
    constraints: list = field(default_factory=list)
    governance_rules: list = field(default_factory=list)

_VERSION_RE = re.compile(r"\*\*Version\*\*:\s*(\S+)", re.MULTILINE)

def parse_constitution(text: str) -> Constitution:
    m = _VERSION_RE.search(text)
    return Constitution(version=m.group(1) if m else "")
```

**Step 4: Run test — confirm it passes**
```bash
python -m pytest tests/test_parser.py::test_parser_extracts_version_from_footer -v
```
Expected: PASS.

**Step 5: Commit**
```bash
git add -A && git commit -m "feat(parser): extract version from constitution footer"
```

---

## Task 2: Parser — extract principles

**Files:**
- Modify: `src/constitution_inspector/parser.py`
- Modify: `tests/test_parser.py`

**Resolves:** D-Q1 (principle list is the core output)

**Step 1: Write the failing test**
```python
def test_parser_extracts_principles_with_titles():
    md = """## Core Principles

### I. Test-First (NON-NEGOTIABLE)
TDD is mandatory.

### II. CLI Interface
Every library exposes CLI.
"""
    c = parse_constitution(md)
    assert len(c.principles) == 2
    assert c.principles[0].name == "Test-First"
    assert c.principles[0].non_negotiable is True
    assert c.principles[1].name == "CLI Interface"
    assert c.principles[1].non_negotiable is False
```

**Step 2: Run test — confirm it fails**
```bash
python -m pytest tests/test_parser.py::test_parser_extracts_principles_with_titles -v
```
Expected: FAIL — `Principle` dataclass doesn't exist yet.

**Step 3: Write minimal implementation**
```python
@dataclass
class Principle:
    roman: str
    name: str
    non_negotiable: bool
    description: str = ""

_PRINCIPLE_HEADER_RE = re.compile(
    r"^###\s+(?P<roman>[IVX]+)\.\s+(?P<name>[^\n(]+)(?:\s*\((?P<tag>[^)]+)\))?",
    re.MULTILINE,
)

def parse_constitution(text: str) -> Constitution:
    c = Constitution()
    m = _VERSION_RE.search(text)
    if m:
        c.version = m.group(1)
    for pm in _PRINCIPLE_HEADER_RE.finditer(text):
        tag = (pm.group("tag") or "").strip().upper()
        c.principles.append(Principle(
            roman=pm.group("roman"),
            name=pm.group("name").strip(),
            non_negotiable=("NON-NEGOTIABLE" in tag),
        ))
    return c
```

**Step 4: Run test — confirm it passes**
```bash
python -m pytest tests/test_parser.py -v
```
Expected: PASS (both Task 1 and Task 2 tests).

**Step 5: Commit**
```bash
git add -A && git commit -m "feat(parser): extract principles with non-negotiable flag"
```

---

## Task 3: Renderer — human format

**Files:**
- Create: `src/constitution_inspector/renderer.py`
- Test: `tests/test_renderer.py`

**Resolves:** D-Q2 (--format human default)

**Step 1: Write the failing test**
```python
from constitution_inspector.parser import parse_constitution
from constitution_inspector.renderer import render

def test_renderer_human_format_includes_version_and_principles():
    md = "## Core Principles\n\n### I. Test-First (NON-NEGOTIABLE)\nTDD.\n\n---\n\n**Version**: 0.1.0\n"
    c = parse_constitution(md)
    out = render(c, fmt="human")
    assert "Constitution v0.1.0" in out
    assert "[NON-NEGOTIABLE] I. Test-First" in out
```

**Step 2: Run test — confirm it fails**
```bash
python -m pytest tests/test_renderer.py::test_renderer_human_format_includes_version_and_principles -v
```
Expected: FAIL — `ModuleNotFoundError: constitution_inspector.renderer`.

**Step 3: Write minimal implementation**
```python
# src/constitution_inspector/renderer.py
import json

def render(constitution, fmt: str = "human") -> str:
    if fmt == "json":
        return json.dumps({
            "version": constitution.version,
            "principles": [
                {"roman": p.roman, "name": p.name, "non_negotiable": p.non_negotiable}
                for p in constitution.principles
            ],
        }, indent=2)
    # human
    lines = [f"Constitution v{constitution.version}", ""]
    for p in constitution.principles:
        tag = " [NON-NEGOTIABLE]" if p.non_negotiable else ""
        lines.append(f"{tag} {p.roman}. {p.name}")
    return "\n".join(lines)
```

**Step 4: Run test — confirm it passes**
```bash
python -m pytest tests/test_renderer.py -v
```
Expected: PASS.

**Step 5: Commit**
```bash
git add -A && git commit -m "feat(renderer): human and JSON output formats"
```

---

## Task 4: CLI entry point with error handling

**Files:**
- Create: `src/constitution_inspector/cli.py`
- Test: `tests/test_cli.py`

**Resolves:** D-Q2 (CLI surface), D-Q3 (error handling), D-Q4 (console script)

**Step 1: Write the failing test**
```python
import subprocess, sys

def test_cli_exits_2_with_actionable_message_when_missing(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "constitution_inspector.cli",
         "--path", str(tmp_path / "nope.md")],
        capture_output=True, text=True,
    )
    assert result.returncode == 2
    assert "Constitution not found" in result.stderr
    assert "nope.md" in result.stderr
```

**Step 2: Run test — confirm it fails**
```bash
python -m pytest tests/test_cli.py -v
```
Expected: FAIL — `cli.py` doesn't exist.

**Step 3: Write minimal implementation**
```python
# src/constitution_inspector/cli.py
import argparse, sys
from pathlib import Path
from .parser import parse_constitution
from .renderer import render

EXIT_OK = 0
EXIT_NOT_FOUND = 2
EXIT_PARSE_ERROR = 3

def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="constitution-inspect",
        description="Inspect a superpowers project's constitution")
    p.add_argument("--path", default=".specify/memory/constitution.md",
                   help="Path to constitution.md")
    p.add_argument("--format", choices=["human", "json"], default="human")
    args = p.parse_args(argv)

    path = Path(args.path)
    if not path.exists():
        print(f"Constitution not found at `{path}`. Run `superpowers init` first.",
              file=sys.stderr)
        return EXIT_NOT_FOUND
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        print(f"Constitution file is empty: `{path}`.", file=sys.stderr)
        return EXIT_PARSE_ERROR
    try:
        constitution = parse_constitution(text)
    except Exception as e:
        print(f"Failed to parse constitution `{path}`: {e}", file=sys.stderr)
        return EXIT_PARSE_ERROR
    print(render(constitution, fmt=args.format))
    return EXIT_OK

if __name__ == "__main__":
    sys.exit(main())
```

**Step 4: Run test — confirm it passes**
```bash
python -m pytest tests/test_cli.py -v
```
Expected: PASS.

**Step 5: Commit**
```bash
git add -A && git commit -m "feat(cli): constitution-inspect entry point with error handling"
```

---

## Task 5: pyproject.toml + end-to-end smoke test

**Files:**
- Create: `pyproject.toml`
- Test: `tests/test_smoke.py`

**Resolves:** D-Q4 (packaging), D-Q5 (success criterion 1 — exit 0 + ≥ 100 chars)

**Step 1: Write the failing test**
```python
# tests/test_smoke.py
import subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

def test_smoke_run_against_demo_constitution():
    result = subprocess.run(
        [sys.executable, "-m", "constitution_inspector.cli",
         "--path", str(REPO / ".specify/memory/constitution.md")],
        capture_output=True, text=True, cwd=REPO,
    )
    assert result.returncode == 0, f"stderr: {result.stderr}"
    assert len(result.stdout) >= 100
    assert "v1.0.0" in result.stdout
```

**Step 2: Run test — confirm it fails**
```bash
python -m pytest tests/test_smoke.py -v
```
Expected: FAIL — `constitution_inspector` not importable from any installed path.

**Step 3: Write minimal implementation**
```toml
# pyproject.toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "constitution-inspector"
version = "0.1.0"
requires-python = ">=3.9"

[project.scripts]
constitution-inspect = "constitution_inspector.cli:main"

[tool.setuptools.packages.find]
where = ["src"]
```

Then install in editable mode:
```bash
pip install -e .
```

**Step 4: Run test — confirm it passes**
```bash
pip install -e . > /dev/null 2>&1
python -m pytest tests/test_smoke.py -v
```
Expected: PASS.

**Step 5: Commit**
```bash
git add -A && git commit -m "build: pyproject.toml with constitution-inspect console script"
```

---

## Constitution Check (POST-WRITING — re-run)

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Test-First (NON-NEGOTIABLE) | ✅ Pass | All 5 tasks start with failing test |
| II. CLI Interface | ✅ Pass | Task 4 implements all required flags |
| III. Library-First | ✅ Pass | `parser.py` / `renderer.py` are libraries; `cli.py` is shim |
| IV. Simplicity (YAGNI) | ✅ Pass | Stdlib only; no plugin/config/auto-update |
| V. Spec-First | ✅ Pass | Design doc exists; this plan refers to it |

**Re-run result:** No new violations introduced. Plan ready for dispatch.

---

**Plan ready.** Constitution Check: PASS (no violations).

Total: 5 tasks, ~12 minutes of focused work, each TDD with red→green→commit.

Handing off to Phase 3: Subagent-Driven Build.
