---
name: superpowers
description: >
  Spec-first, TDD, subagent-driven software development workflow. Use when:
  (1) building any new feature or app — triggers brainstorm → plan → subagent execution loop,
  (2) debugging a bug or test failure — triggers systematic root-cause process,
  (3) user says "let's build", "help me plan", "I want to add X", or "this is broken",
  (4) completing a feature branch — triggers test verification + merge/PR options.
  NOT for: one-liner fixes (just edit), reading code, or non-code tasks.
  Requires exec tool and sessions_spawn.

  Brainstorming phase uses Spec Kit's 12-category ambiguity taxonomy and
  5-question cap. Writing-plans phase uses Spec Kit's Constitution Check
  hard gate against `.specify/memory/constitution.md`.
linked_files:
  references:
    - references/brainstorming.md
    - references/writing-plans.md
    - references/subagent-development.md
    - references/systematic-debugging.md
    - references/constitution-authoring.md
    - references/tdd.md
    - references/finishing-branch.md
    - references/plan-template-pitfalls.md
    - references/examples/constitution-inspector.md
  templates:
    - templates/constitution-template.md
---

# Superpowers — OpenClaw Edition

Adapted from [obra/superpowers](https://github.com/obra/superpowers), with the
**12-category ambiguity taxonomy**, **5-question clarification cap**,
**Clarifications increment-update pattern**, and **Constitution Check
hard gate** grafted in from [github/spec-kit](https://github.com/github/spec-kit)
(MIT, 2025-09). Mandatory workflow — not suggestions.

## The Pipeline

```
Idea → Brainstorm → Plan → Subagent-Driven Build (TDD) → Code Review → Finish Branch
         │            │
         │            └─ Constitution Check (grafted from Spec Kit) — hard gate
         └─ 12-category taxonomy + 5-question cap (grafted from Spec Kit)
```

Every coding task follows this pipeline. "Too simple to need a design" is always wrong.

---

## Phase 1: Brainstorming

**Trigger:** User wants to build something. Activate before touching any code.

**See:** [references/brainstorming.md](references/brainstorming.md)

**Summary:**
1. Explore project context (files, docs, recent commits)
2. Check for project constitution at `.specify/memory/constitution.md`
   (create one as deliverable if missing — see [references/constitution-authoring.md](references/constitution-authoring.md))
3. **Run 12-category ambiguity scan** (grafted from Spec Kit) — mark each
   category Clear / Partial / Missing
4. Ask clarifying questions — **one at a time**, multiple choice preferred,
   **capped at 5 high-impact questions per session** (grafted from Spec Kit)
5. Propose 2–3 approaches with trade-offs + recommendation
6. Present design in sections, get approval after each
7. Write design doc → `docs/plans/YYYY-MM-DD-<topic>-design.md` with a
   `## Clarifications` section (grafted from Spec Kit) → commit
8. Hand off to **Phase 2: Writing Plans**

**HARD GATE:** Do NOT write any code until user approves design.

---

## Phase 2: Writing Plans

**Trigger:** Design approved. Activated by brainstorming phase.

**See:** [references/writing-plans.md](references/writing-plans.md), [references/constitution-authoring.md](references/constitution-authoring.md)

**Summary:**
1. Load context: design doc + `## Clarifications` + project constitution
2. **Constitution Check (grafted from Spec Kit)** — every plan must declare
   which principles it touches; violations of NON-NEGOTIABLE principles are
   blockers; other violations go in a `Complexity Tracking` table with rationale
3. Write a detailed task-by-task implementation plan
4. Each task = 2–5 minutes: write test → watch fail → implement → watch pass → commit
5. Save to `docs/plans/YYYY-MM-DD-<feature>.md`
6. **Re-run Constitution Check** (post-writing) — new tasks may have introduced violations
7. Announce: `"I'm using the writing-plans skill to create the implementation plan, and the constitution-check skill to verify the plan against the project constitution."`
8. After saving, offer two execution modes:
  - **Subagent-driven (current session):** `sessions_spawn` per task + two-stage review
    + constitution injected into implementer subagent's CONTEXT
  - **Manual execution:** User runs tasks themselves

---

## Phase 3: Subagent-Driven Development

**Trigger:** Plan exists, user chooses subagent-driven execution.

**See:** [references/subagent-development.md](references/subagent-development.md)

**Per-task loop (OpenClaw):**
1. `sessions_spawn` an implementer subagent with task + full plan context
2. Wait for completion announcement
3. `sessions_spawn` a spec-reviewer subagent → must confirm code matches spec
4. `sessions_spawn` a code-quality reviewer subagent → must approve quality
5. Fix any issues, re-review if needed
6. Mark task done, move to next
7. Final: dispatch overall code reviewer → hand off to Phase 5

**TDD is mandatory in every task.** See [references/tdd.md](references/tdd.md).

---

## Phase 4: Systematic Debugging

**Trigger:** Bug, test failure, unexpected behaviour — any technical issue.

**See:** [references/systematic-debugging.md](references/systematic-debugging.md)

**HARD GATE:** No fixes without root cause investigation first.

**Four phases:**
1. Root Cause Investigation (read errors, reproduce, check recent changes, trace data flow)
2. Pattern Analysis (find working examples, compare, identify differences)
3. Hypothesis + Testing (one hypothesis at a time, test to prove/disprove)
4. Fix + Verification (fix at root, not symptom; verify fix doesn't break anything)

---

## Phase 5: Finishing a Branch

**Trigger:** All tasks complete, all tests pass.

**See:** [references/finishing-branch.md](references/finishing-branch.md)

**Summary:**
1. Verify all tests pass
2. Determine base branch
3. Present 4 options: merge locally / push + PR / keep / discard
4. Execute choice
5. Clean up

---

## OpenClaw Subagent Dispatch Pattern

When dispatching implementer or reviewer subagents, use `sessions_spawn`:

```
Goal: [one sentence]
Context: [why it matters, which plan file]
Files: [exact paths]
Constitution: [path to .specify/memory/constitution.md] — subagent must read and respect
Constraints: [what NOT to do — no scope creep, TDD only]
Verify: [how to confirm success — tests pass, specific command]
Task text: [paste full task from plan]
```

Run `sessions_spawn` with the task as a detailed prompt. The sub-agent announces results automatically.

---

## What was grafted from Spec Kit (and why)

> **Why graft?** Spec Kit (github/spec-kit, MIT, 2025-09) solves "specs are
> vague and AI agents guess". Superpowers solves "subagents go off the rails".
> They solve different problems, so we graft Spec Kit's *spec-quality* tools
> into Superpowers' *subagent-discipline* workflow — without replacing
> either.

| Spec Kit piece | What it does | Where it lives in superpowers |
|---|---|---|
| 12-category ambiguity taxonomy | Drives systematic question selection | `references/brainstorming.md` Step 3 |
| 5-question cap per session | Prevents marathon brainstorm sessions | `references/brainstorming.md` Step 4 |
| `## Clarifications` increment section | Records decisions as they're made | `references/brainstorming.md` "Recording clarifications" |
| Constitution Check (hard gate) | Forces plans to align with project principles | `references/writing-plans.md` Step 2 + 4 |
| Constitution file & template | Project-scoped principle document | `templates/constitution-template.md` + `references/constitution-authoring.md` |
| Multi-choice question format with recommended answer | Structures user input | `references/brainstorming.md` "How to format each question" |

| What was **NOT** grafted (and why) |
|---|
| Spec Kit's 6-step `specify → clarify → plan → tasks → implement` flow — replaced by superpowers' 5-phase Pipeline. Adding both would create a 9-step monster. |
| Spec Kit's "tests are OPTIONAL" — superpowers' TDD is mandatory. |
| Spec Kit's single-agent `implement` command — superpowers uses multi-subagent dispatch with two-stage review. |
| Spec Kit's standalone `__SPECKIT_COMMAND_*__` slash commands — superpowers dispatches skills at the right phase boundary, not on user demand. |

---

## Key Principles

- **One question at a time** during brainstorm (max 5 per session — see `references/brainstorming.md`)
- **TDD always** — write failing test first, delete code written before tests
- **YAGNI** — remove unnecessary features from all designs
- **DRY** — no duplication
- **Systematic over ad-hoc** — follow the process especially under time pressure
- **Evidence over claims** — verify before declaring success
- **Frequent commits** — after each green test
- **Constitution Check before dispatch** — every plan must pass the Constitution Check; subagents must read the constitution before acting
