# Worked Example — Constitution Inspector

> A complete, end-to-end superpowers pipeline run. Use it as
> "what good looks like" when planning your own features, or as a smoke
> test for the skill itself.

## What this example builds

A small Python CLI: `constitution-inspect` reads a project's
`.specify/memory/constitution.md` and prints the version + principle
list in human or JSON format.

```
$ constitution-inspect
Constitution v1.0.0

 [NON-NEGOTIABLE] I. Test-First
 II. CLI Interface
 III. Library-First
 IV. Simplicity
 V. Spec-First
```

```
$ constitution-inspect --format json | jq .principles[0]
{
  "roman": "I",
  "name": "Test-First",
  "non_negotiable": true
}
```

## Repository layout (what each artifact is)

```
examples/constitution-inspector/
├── .specify/memory/constitution.md       ← Project Constitution (5 principles, v1.0.0)
├── docs/plans/
│   ├── 2026-06-05-constitution-inspector-design.md    ← Phase 1 deliverable
│   └── 2026-06-05-constitution-inspector-plan.md      ← Phase 2 deliverable
├── src/constitution_inspector/
│   ├── __init__.py
│   ├── parser.py                         ← markdown → dataclass
│   ├── renderer.py                       ← dataclass → string (human/json)
│   └── cli.py                            ← argparse + exit codes
├── tests/
│   ├── conftest.py                       ← adds src/ to sys.path for pytest
│   ├── test_parser.py                    ← 2 tests
│   ├── test_renderer.py                  ← 2 tests
│   ├── test_cli.py                       ← 2 tests
│   └── test_smoke.py                     ← 2 end-to-end tests
└── pyproject.toml                        ← entry point: constitution-inspect
```

## How to run it

### 1. Install in editable mode (recommended)

This makes `constitution-inspect` available as a console script and
puts `src/constitution_inspector/` on `sys.path` for both pytest and
subprocess-based CLI tests.

```bash
cd examples/constitution-inspector
python3 -m pip install -e .
```

### 2. Run the CLI directly

```bash
# From the example directory, using the installed entry point:
constitution-inspect
constitution-inspect --format json

# Or without installing, by module path + PYTHONPATH:
PYTHONPATH=src python3 -m constitution_inspector.cli
```

### 3. Run the test suite

```bash
cd examples/constitution-inspector
python3 -m pytest tests/ -v
```

**Expected:** `8 passed` (2 parser + 2 renderer + 2 cli + 2 smoke).

> **Note:** this example uses `pip install -e .` for the canonical
> sys.path setup. If you skip install and just want to peek, you can
> also run with `PYTHONPATH=src` (see "Common Mistakes" below for why
> this matters).

## Why it's a good example

- **Small enough to read in one sitting** — 5 tasks, 8 tests, 834 LOC
- **Exercises every pipeline stage** — Constitution creation,
  12-category scan, 5-question clarification, plan with Constitution
  Check gate, TDD red→green per task, finishing-branch merge
- **Surfaced real plan-template gaps** — see
  `../../references/plan-template-pitfalls.md` for the 3
  environment-shaped issues this example hit (Python version,
  sys.path, subprocess PYTHONPATH)
- **Reproducible** — anyone with this zip can `cd` in, `pip install
  -e .`, run tests, and verify

## Pipeline trace (what each stage produced)

| Stage | Artifact | Notable content |
|---|---|---|
| Constitution | `.specify/memory/constitution.md` v1.0.0 | 5 principles; Principle I marked NON-NEGOTIABLE |
| Brainstorm | `docs/plans/2026-06-05-constitution-inspector-design.md` | 12-category scan table; 5 answered Q's in `## Clarifications`; Q6/Q7 marked Deferred |
| Plan | `docs/plans/2026-06-05-constitution-inspector-plan.md` | Constitution Check (PRE) 5/5 PASS; 5 TDD tasks with full code pasted; re-run Constitution Check (POST) 5/5 PASS |
| Implementation | `src/constitution_inspector/{parser,renderer,cli}.py` + 4 test files | 8/8 tests PASS; working tree clean post-merge |
| Finishing | `feat/constitution-inspector` → `git merge --no-ff` → branch -d | Merge commit visible in history |

## Success criteria (D-Q5 from the brainstorm)

| # | Criterion | Result |
|---|---|---|
| SC-1 | `constitution-inspect` exits 0, stdout ≥ 100 chars | PASS (5 lines, 200+ chars) |
| SC-2 | `--format json` is valid JSON with `version` + `principles` | PASS |
| SC-3 | Missing file → exit 2, stderr has actionable hint + path | PASS |
| SC-4 | Test suite covers 4 error scenarios + 1 happy path | PASS (8/8 tests) |

## What this example deliberately does NOT show

- **Multi-agent dispatch** — this was a single-LLM inline run. The
  `sessions_spawn` / two-stage review pattern lives in
  `../../references/subagent-development.md`
- **Push + PR flow** — no remote configured in the demo. See
  `../../references/finishing-branch.md` Option 2.
- **Debugging** — no bugs to fix; the systematic-debugging phase
  wasn't triggered. See `../../references/systematic-debugging.md`.
- **Constitution amendment** — constitution stayed at v1.0.0. The
  amendment process is in `../../references/constitution-authoring.md`.

## Common mistakes when reproducing

These are the 3 pitfalls from the original run, kept here so you
don't fall into the same holes:

1. **Python version mismatch** — if the example says `requires-python
   = ">=3.9"` and your system has 3.7, `pip install -e .` will reject
   the env. Check `python3 --version` first.
2. **Forgetting `pip install -e .`** — without it, the test suite
   fails with `ModuleNotFoundError: No module named
   'constitution_inspector'`. The `tests/conftest.py` only patches
   sys.path for in-process pytest runs, not for subprocesses.
3. **Subprocess tests without PYTHONPATH** — if a test calls
   `subprocess.run([sys.executable, "-m", "constitution_inspector.cli", ...])`
   without setting `PYTHONPATH` in the child env, it fails because
   the parent's sys.path patch doesn't inherit. (This example's
   `test_cli.py` and `test_smoke.py` both set PYTHONPATH explicitly.)

See `../../references/plan-template-pitfalls.md` for the full
checklist to run BEFORE writing a plan.

## Origin

Captured 2026-06-05 from an end-to-end superpowers pipeline run. Two
purposes:

1. Show new agents what "good" looks like across all 5 pipeline stages
2. Surface plan-template gaps that pure skill editing couldn't catch
   (see the 3 pitfalls in `../../references/plan-template-pitfalls.md`)
