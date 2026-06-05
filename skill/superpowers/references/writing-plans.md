# Writing Plans Reference

Source: obra/superpowers writing-plans skill, with Spec Kit's Constitution
Check gate grafted in as a hard pre-dispatch step.

## Overview

Write a detailed implementation plan before touching code. Each task must be
granular enough for an agent with no project context to execute correctly.

Announce at start: "I'm using the writing-plans skill to create the
implementation plan, and the constitution-check skill to verify the plan
against the project constitution."

## The Plan Pipeline (with Constitution Check gate)

```
1. Load context (design doc + constitution + clarifications)
2. Constitution Check ← GRAFTED FROM SPEC KIT — hard gate
3. Write plan (header + task list with TDD steps)
4. Constitution Check (re-confirm)  ← re-run after writing
5. Announce + offer execution modes
```

## Step 1: Load context (read these in order)

Before writing a single task, read:

1. **Design doc**: `docs/plans/YYYY-MM-DD-<topic>-design.md` (from brainstorming)
2. **`## Clarifications` section** in the design doc — list of decisions
   already made. **Do not re-ask the user** for anything in this section.
3. **Project constitution**: `.specify/memory/constitution.md` (if exists).
   If missing, **stop and create it first** (see `references/constitution-authoring.md`).
4. **Deferred clarifications** from brainstorm — fold them into your plan
   tasks explicitly ("Task N: research and document deployment platform —
   resolves Deferred Q6 from brainstorm").
5. **Environment pitfalls checklist** — read
   `references/plan-template-pitfalls.md` before pasting any
   `requires-python` / `pip install` / `pytest` command into the plan.
   The template assumes an environment that may not match reality; this
   file is the only place the gap is caught.

## Step 2: Constitution Check (hard gate)

> **Grafted from Spec Kit's `plan-template.md` (Constitution Check section)
> and the `plan.md` slash command. This is the most important change in
> the grafted workflow — it turns the constitution from a document into
> an enforced rule.**

Before writing any task, produce a **Constitution Check** section that
maps every plan-level decision against the constitution's principles.

```markdown
## Constitution Check

*GATE: Must pass before any subagent dispatch. Re-check after writing tasks.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Test-First (NON-NEGOTIABLE) | ✅ Pass | Every task starts with a failing test |
| II. Library-First | ⚠️ Justified violation | See Complexity Tracking |
| III. CLI Interface | ✅ Pass | All new modules expose CLI entry points |
| IV. Integration Testing | ✅ Pass | Plan includes a contract test task for the new API |
| V. Simplicity (YAGNI) | ✅ Pass | No speculative abstractions |

**Violations requiring justification:**

| Violation | Why needed | Simpler alternative rejected because |
|-----------|------------|--------------------------------------|
| II. Library-First: shipping standalone CLI without library wrapper | User requires shell-only deployment for v1 | Wrapping in library adds 2 days with no v1 benefit; can be refactored in v2 |
```

### Rules

- **NON-NEGOTIABLE principles cannot be violated.** If a plan would violate
  one, you must amend the constitution first (via Governance) before
  proceeding. Do not silently skip.
- **Other principles** can be violated only with a row in the
  `Complexity Tracking` table explaining the rejection of a simpler
  alternative.
- **Re-run the check after writing all tasks.** A plan that introduces
  new patterns during writing may have introduced new violations.

### What goes in the plan header (required)

```markdown
# [Feature Name] Implementation Plan

> **For implementer:** Use TDD throughout. Write failing test first. Watch
> it fail. Then implement. Respect the project constitution in
> `.specify/memory/constitution.md`.

**Goal:** [One sentence describing what this builds]

**Architecture:** [2–3 sentences about approach]

**Tech Stack:** [Key technologies/libraries]

**Constitution:** v[X.Y.Z] ratified [YYYY-MM-DD] — relevant principles
listed in the Constitution Check section below.

**Clarifications inherited from brainstorm:** See `## Clarifications` in
the design doc; tasks marked with `(resolves D-Q[N])` reference them.
```

## Step 3: Task Granularity

Each step = one action, 2–5 minutes:

```markdown
### Task N: [Component Name]

**Files:**
- Create: `exact/path/to/file.py`
- Modify: `exact/path/to/existing.py`
- Test: `tests/exact/path/to/test_file.py`

**Resolves**: [optional] `D-Q[N]` from design doc clarifications, or "n/a"

**Step 1: Write the failing test**
[paste exact test code]

**Step 2: Run test — confirm it fails**
Command: `pytest tests/path/test.py::test_name -v`
Expected: FAIL — "function not defined" or similar

**Step 3: Write minimal implementation**
[paste exact implementation code]

**Step 4: Run test — confirm it passes**
Command: `pytest tests/path/test.py::test_name -v`
Expected: PASS

**Step 5: Commit**
`git add <files> && git commit -m "feat: <description>"`
```

## Rules

- Exact file paths always — no vague references
- Complete code in plan — not "add validation here"
- Exact commands with expected output
- DRY, YAGNI, TDD, frequent commits after each green test
- **Every task must include its TDD steps** (superpowers rule, preserved —
  Spec Kit makes tests OPTIONAL, superpowers does not)
- **Reference the constitution in the plan header** (grafted)
- **Reference deferred clarifications explicitly** (grafted)

## Step 4: Re-run Constitution Check (post-writing)

After writing all tasks, ask:

1. Did any new task introduce a pattern that violates a principle I haven't
   justified?
2. Did I create a "library-like" module that the constitution says should
   be a library-first deliverable?
3. Did I add tests where the constitution requires them?

If yes, either:
- Refactor the plan to comply, or
- Add a new row to `Complexity Tracking` with the rejection-of-simpler
  rationale

## Step 5: Execution Handoff

After saving plan, offer:

> "Plan saved to `docs/plans/<filename>.md` (Constitution Check: PASS / N
> justified violations). Two execution options:
>
> 1. **Subagent-Driven** — I dispatch a fresh sub-agent per task, with
>    the constitution attached to its context. Review between tasks.
> 2. **Manual** — You run the tasks yourself
>
> Which approach?"

If Subagent-Driven: proceed to subagent-development phase. **The
implementer subagent's CONTEXT block must include the constitution
path** so the subagent can self-check during implementation (see
`references/subagent-development.md`).

## Source

This document synthesises:
- `obra/superpowers/writing-plans` (original)
- `github/spec-kit/templates/plan-template.md` (Constitution Check structure, MIT)
- `github/spec-kit/templates/commands/plan.md` (gate semantics, MIT)

Adapted to fit superpowers' Pipeline: the Constitution Check is a
deliverable section of every plan, not a separate phase.
