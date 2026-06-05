# Superpowers Demo Constitution

> Created during Phase 1 Brainstorm as a deliverable. v1.0.0.
> Adapted from `templates/constitution-template.md` (grafted from Spec Kit).

## Core Principles

### I. Test-First (NON-NEGOTIABLE)
TDD is mandatory for every feature task. Failing test written first → confirmed red
→ minimal implementation → confirmed green → commit. No production code without a
failing test first. Delete any code written before its test.

### II. CLI Interface
Every library exposes its functionality via CLI. Text I/O protocol:
stdin/args → stdout, errors → stderr. Support both human-readable and
JSON output (`--json` flag).

### III. Library-First
Every feature starts as a standalone library. Libraries are self-contained,
independently testable, documented. Clear purpose required — no
organizational-only libraries.

### IV. Simplicity (YAGNI)
Start simple. No speculative features, no premature abstractions, no
configurability for non-existent use cases. Complexity is justified in a
`Complexity Tracking` table inside the plan.

### V. Spec-First
Every feature has a written design doc + clarifications before code is
written. Design docs live in `docs/plans/YYYY-MM-DD-<topic>-design.md`.

---

## Additional Constraints

- Python 3.11+ (matches system default; no exotic deps)
- Test framework: `pytest` (de facto standard; no need to add alternatives)
- All CLI commands exit 0 on success, non-zero on error
- All CLI commands support `--help` and `--version`

## Development Workflow

- Branch naming: `feat/<short-name>` (lowercase, hyphens)
- Commit format: `type(scope): description` (Conventional Commits)
- Each task = one commit (after green test)
- No force-pushes; squash only at PR merge time

## Governance

- Constitution supersedes all other practices
- Amendments require: (1) documented change in this file,
  (2) explicit user approval, (3) version bump
- Every plan must include a Constitution Check section
- Violations of NON-NEGOTIABLE principles are blockers; other violations
  require justification in the plan's `Complexity Tracking` table

---

**Version**: 1.0.0
**Ratified**: 2026-06-05
**Last Amended**: 2026-06-05
