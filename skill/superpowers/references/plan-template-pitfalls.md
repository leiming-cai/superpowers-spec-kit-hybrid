# Plan Template Pitfalls — Lessons From Real Plans

> **Why this exists:** the writing-plans template is comprehensive on the
> *shape* of a good plan (Constitution Check, TDD task steps, file paths
> pasted in) but the *environment* assumptions it makes are silently
> fragile. This file collects every environment-shaped gap that an
> end-to-end demo surfaced, so the next plan writer checks them BEFORE
> pasting the template text.

## How to use this file

Read this **before** writing a plan, and treat the checklist below as a
prerequisite alongside the existing `## Step 1: Load context` block. The
template's "exact file paths and exact commands" rule only works if the
environment can execute them — this file is what makes that executable.

## Environment Checklist (run before writing the plan)

### 1. Verify the runtime version before stating `requires-python`

- **Symptom:** plan says `requires-python = ">=3.11"`, system has 3.9.6.
  Plan passes Constitution Check, but `pip install -e .` rejects the env.
- **Fix:** before pasting any version string, run:
  ```bash
  python3 --version
  ```
  If the system default doesn't match the plan's assumption, either (a)
  rewrite the plan to match reality, or (b) flag it explicitly and add a
  "How to install Python X.Y" task at the start of the plan.
- **Why this matters:** the Constitution Check doesn't catch env
  mismatches — it only checks principle alignment. Version drift is a
  *runtime* gate that the template doesn't currently cover.

### 2. Make `src/` importable from tests before writing test commands

- **Symptom:** plan says `pytest tests/test_parser.py`. Test fails with
  `ModuleNotFoundError: No module named 'pkg'`. The src/ layout is correct;
  pytest just doesn't know where to look.
- **Fix options, in preference order:**
  1. **`pip install -e .`** — the template's intended path; works for
     every test invocation including subprocess-based ones
  2. **`tests/conftest.py` with `sys.path.insert(0, str(SRC))`** —
     convenient for in-process pytest runs, but does NOT propagate to
     subprocesses (see pitfall 3)
  3. **`[tool.pytest.ini_options] pythonpath = ["src"]` in pyproject.toml**
     — pytest-only, doesn't help subprocess invocations either
- **Recommendation:** if your plan includes subprocess-based CLI tests,
  go with option 1 (install -e). Otherwise option 2 is enough.

### 3. Subprocess Python invocations do NOT inherit the parent's sys.path

- **Symptom:** `conftest.py` patches sys.path, in-process tests pass.
  `subprocess.run([sys.executable, "-m", "pkg.cli"], ...)` fails with
  `ModuleNotFoundError` in the child process. This bit the constitution-
  inspector demo — a CLI test that ran fine in the developer's shell
  failed in pytest because pytest's conftest patch was scoped to the
  parent process.
- **Fix:** in any test that calls `subprocess.run([sys.executable, ...])`,
  explicitly pass `PYTHONPATH` in the child's env:
  ```python
  import os, subprocess, sys
  from pathlib import Path

  REPO = Path(__file__).resolve().parent.parent
  SRC = REPO / "src"

  def _run_cli(*args):
      env = os.environ.copy()
      env["PYTHONPATH"] = f"{SRC}{os.pathsep}{env.get('PYTHONPATH','')}"
      return subprocess.run(
          [sys.executable, "-m", "pkg.cli", *args],
          capture_output=True, text=True, cwd=str(REPO), env=env,
      )
  ```
  Or just `pip install -e .` once at the top of the test file.
- **Why this matters:** CLI tests almost always need subprocess (to test
  the real entry point, exit codes, stderr routing). Every plan that has
  a CLI needs to either install -e or set PYTHONPATH in the test helper.

### 4. When the spec says one Python version and the env has another, AMEND THE PLAN, not the env

- The Constitution Check has a clause for "violations with justification"
  but environment drift isn't a Constitution violation — it's a plan-
  internal inconsistency. Catch it in the planning phase, not at
  implementation.

## What this checklist does NOT cover

- Network/install errors (`pip install` failing for external reasons)
- Missing system binaries (`brew install`, `apt install`)
- CI vs local env drift

These are external to plan-writing. The Pitfalls checklist above is only
for assumptions the **plan itself** makes about the runtime.

## Origin

This file is the distilled result of one end-to-end superpowers demo
(2026-06-05, project: constitution-inspector). All three pitfalls bit
the demo, all three surfaced in the form of a failing test, all three
required a commit-留痕 fix outside the original plan. Future plans that
do this check upfront avoid the fix-after-red cycle.

## When to update this file

- New environment-shaped gap discovered in a plan that came from this template
- A new test framework gets added to the recommended stack
- A "this is obvious, why is it here" entry — promote it to template
  body and remove from this list
