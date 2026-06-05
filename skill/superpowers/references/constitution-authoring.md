# Project Constitution Authoring

> **Borrowed from GitHub Spec Kit's `constitution-template.md` and the
> `constitution` slash command. Adapted for superpowers.**
>
> The constitution is the **hard gate** between Phase 1 (Brainstorm) and
> Phase 2 (Writing Plans). If no constitution exists, Phase 2 must create one
> before any plan is written. If a constitution exists, Phase 2 must run a
> **Constitution Check** — every plan must declare which principles it touches
> and justify any violations.

## When to create

| Situation | Action |
|---|---|
| New project, no `.specify/memory/constitution.md` | **Brainstorm phase creates it as a deliverable** (Step 5) |
| Existing project, no constitution yet | **Writing-plans phase creates it before any plan is written** (Gate 0) |
| Existing project, constitution already exists | Read it, respect it, run Constitution Check on the plan |
| Constitution exists but feels stale (>6 months) | Propose amendments in a brainstorming session, get explicit approval, commit |

## What goes in (from Spec Kit, filtered for superpowers use)

### Core Principles (5 max, one paragraph each)
Pick from these proven categories, customise to your project:

1. **Test-First (NON-NEGOTIABLE)** — TDD is the default for every task
2. **Library-First** — every feature starts as a standalone library
3. **CLI Interface** — every library exposes functionality via CLI (stdin/args → stdout, errors → stderr)
4. **Integration Testing** — focus areas: new contracts, inter-service comms, shared schemas
5. **Observability** — structured logging required, debuggability first
6. **Simplicity (YAGNI)** — start simple, add complexity only with justification
7. **DRY** — single source of truth, no duplication
8. **Spec-First** — every feature has a written spec/design doc before code

**Don't list everything.** Pick the 3–5 that actually shape your day-to-day decisions. A constitution that tries to be everything becomes a constitution that enforces nothing.

### Additional Constraints (optional)
Tech stack locks, security baselines, performance budgets, compliance.

### Development Workflow (optional)
Branch naming, commit format, PR template, review SLA, deployment gate.

### Governance (required)
- Constitution supersedes all other practices
- Amendments require: documented change + explicit approval + migration plan
- Every plan/feature must declare which principles it touches
- Violations must be justified in a `Complexity Tracking` table inside the plan

## File location and lifecycle

```
<repo-root>/.specify/memory/constitution.md
```

- **One per repo.** Not per feature, not per branch.
- Versioned in git. Bump the version field on amendment.
- Read at the start of every brainstorming and writing-plans session.
- Referenced by subagents during dispatch (Constitution Check is part of the
  implementer subagent's CONTEXT block).

## Constitution Check (how the gate works)

When you finish a plan, before any subagent dispatch, you must produce a
**Constitution Check section** in the plan:

```markdown
## Constitution Check

*GATE: Must pass before any subagent dispatch. Re-check after implementation.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Test-First | ✅ Pass | Every task in this plan starts with a failing test |
| II. Library-First | ⚠️ Justified violation | Feature X is a CLI tool, not a library — see Complexity Tracking |
| III. CLI Interface | ✅ Pass | All entry points accept flags + stdin |

**Violations requiring justification:**

| Violation | Why needed | Simpler alternative rejected because |
|-----------|------------|--------------------------------------|
| II. Library-First: shipping CLI tool | User requires shell-based deployment | Wrapping as library + CLI shim adds 2 days for no functional gain |
```

A Critical principle (e.g. "Test-First (NON-NEGOTIABLE)") **cannot be violated**.
If you find yourself wanting to, you need to amend the constitution first
via the Governance process, not skip the principle in this plan.

## Anti-patterns

❌ **Don't** write a 50-section constitution that nobody reads.
✅ **Do** write 3–5 principles that the team can recite from memory.

❌ **Don't** treat the constitution as a static document.
✅ **Do** amend it when reality changes — but explicitly, with a version bump.

❌ **Don't** skip the Constitution Check on "simple" features.
✅ **Do** check every plan. The discipline is in the repetition.

❌ **Don't** put implementation details in the constitution.
✅ **Do** put principles and constraints. The "how" lives in plans.

## Source

This document is a synthesis of:
- `github/spec-kit/templates/constitution-template.md` (MIT)
- `github/spec-kit/templates/commands/constitution.md` (MIT)
- superpowers Key Principles (DRY, YAGNI, TDD, Evidence over claims)

Adapted to fit superpowers' Pipeline: the constitution is a deliverable of
Brainstorm (or the first task of Writing Plans), not a standalone phase.
