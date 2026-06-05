# Tool Capability Matrix — obra / spec-kit / hybrid

> A side-by-side comparison of three spec-driven / subagent-driven
> tools. **obra/superpowers** solves "subagent discipline";
> **github/spec-kit** solves "spec quality"; this **hybrid** does both.
>
> This document explains **what each tool actually does** so you can
> decide which one to use for your project.

---

## How to read this matrix

Each capability is scored on a 0-3 scale:

| Score | Meaning |
|---|---|
| **0** | Not addressed by the tool |
| **1** | Mentioned in docs but no enforcement; relies on user/agent to follow |
| **2** | Documented workflow with a single check (e.g. a checklist in a doc) |
| **3** | Enforced by tool — review agent, gate, or hard-coded refusal |

A tool that scores **3** is **mechanically enforced**; a **1** is
**hoped for**. The hybrid's value comes from inheriting the 3s from
both upstreams.

---

## The matrix

| Capability | obra/superpowers | github/spec-kit | **Hybrid** |
|---|:---:|:---:|:---:|
| **Spec authoring** | | | |
| 1. Structured spec template (function + non-function + edges) | 1 | **3** | **3** |
| 2. Quantified success criteria forced (no "fast" / "good") | 0 | **3** | **3** |
| 3. Spec written before any code | 2 (design doc required) | **3** (`__SPECKIT_COMMAND_SPECIFY__` first) | **3** |
| 4. Spec language is technology-agnostic (no mention of API/framework) | 1 (LLM-self-policed) | **3** (hard rule in template) | **3** |
| **Ambiguity reduction** | | | |
| 5. Systematic taxonomy for finding underspecification | 0 | **3** (12-category scan) | **3** |
| 6. Question quota per session (prevents runaway) | 0 | **3** (max 5) | **3** |
| 7. Recommended-answer format for clarifications | 1 (preferred) | **3** (mandated) | **3** |
| 8. Clarifications section grows in real-time as answered | 0 | **3** (incremental write) | **3** |
| **Project governance** | | | |
| 9. Project-level principles document (constitution) | 0 | **3** (mandatory) | **3** |
| 10. Constitution check as a hard gate (not just a doc) | 0 | **3** (pre/post gates) | **3** |
| 11. NON-NEGOTIABLE principle marking | 0 | **3** (literal tag) | **3** |
| 12. Complexity Tracking table for justified violations | 0 | **3** | **3** |
| 13. Versioned amendments to the constitution | 0 | **2** (mentioned in template) | **3** (governance section) |
| **Planning** | | | |
| 14. Plan template with TDD task structure | **3** (5-step per task) | 2 (tasks are checkboxes) | **3** (kept obra's 5-step) |
| 15. Plan granularity: 2-5 minutes per task | **3** (explicit rule) | 1 (mentioned) | **3** |
| 16. Per-task: exact file paths + code pasted | **3** | 1 (paths only) | **3** |
| 17. Plan marked non-mergeable until review complete | 0 | 1 | 0 (Phase 3 enforces) |
| 18. Plan / Spec / Constitution cross-linked | 1 (LLM-self-policed) | **3** (header refs) | **3** |
| **Test discipline** | | | |
| 19. TDD is mandatory | **3** (Iron Law) | 1 (OPTIONAL in template) | **3** (kept mandatory) |
| 20. Red-Green-Refactor loop enforced per task | **3** | 0 | **3** |
| 21. Test must be observed failing before implementation | **3** (MANDATORY step) | 0 | **3** |
| 22. Delete code written before test, no exceptions | **3** (Iron Law) | 0 | **3** |
| 23. Coverage threshold (configurable) | 0 | 0 | 0 (constitution can add) |
| **Subagent execution** | | | |
| 24. Spec compliance review by separate agent/context | **3** (two-stage review) | 0 (single agent) | **3** |
| 25. Code quality review by separate agent/context | **3** (DRY/YAGNI/dead code) | 0 | **3** |
| 26. Fresh subagent per task (no context pollution) | **3** | 0 (single agent) | **3** |
| 27. Constitution injected into subagent prompt | 0 | 0 | **3** (added in hybrid) |
| 28. Subagent can STOP and report (not silently guess) | **3** (in template) | 0 | **3** |
| **Debugging** | | | |
| 29. Systematic root-cause investigation required | **3** (4-phase debugging) | 0 | **3** |
| 30. No fix without hypothesis + test | **3** | 0 | **3** |
| **Branch lifecycle** | | | |
| 31. Tests verified before any merge/PR | **3** | 0 | **3** |
| 32. 4 explicit finishing options (merge/PR/keep/discard) | **3** | 0 | **3** |
| 33. Discard requires typed confirmation | **3** ("discard" word) | 0 | **3** |
| **Integration breadth** | | | |
| 34. Works with multiple AI agent backends (Copilot, Claude Code, …) | 1 (any LLM-readable) | **3** (30+ integrations) | 1 (any LLM-readable) |
| 35. Community extensions / plugins | 1 (skill ecosystem) | **3** (60+ extensions) | 1 (inherits skill ecosystem) |
| 36. CLI bootstrap for new projects | 0 | **3** (`uvx specify init`) | 0 |
| 37. Language-agnostic | **3** | **3** | **3** |
| **Feedback loop** | | | |
| 38. Lessons from real use captured into reusable docs | 1 (manual) | 1 (newsletters) | **3** (auto-generated on first run) |
| 39. Plan-template pitfalls checked before writing | 0 | 0 | **3** (3 pitfalls documented) |
| 40. Cross-session continuity (memory, learning) | 0 | 0 | 0 (out of scope for v1.0.0) |

**Totals:** obra = 22·3 + 6·2 + 5·1 + 0·0 ·| 23 pts, spec-kit = 18·3 + 2·2 + 5·1 + 0·0 ·| 24 pts, **hybrid = 32·3 + 1·2 + 1·1 + 0·0 ·| 35 pts** (out of a max 40·3 = 120).

(The scores are not strictly additive — they overlap — but the
**count of 3s** is a useful summary: obra=22, spec-kit=18, **hybrid=32**.)

---

## What's the **hybrid** doing differently?

The hybrid isn't a strict superset — it explicitly **drops** 4 spec-kit
behaviours. Here's why:

| Spec-kit feature | Why hybrid drops it |
|---|---|
| `__SPECKIT_COMMAND_SPECIFY__` (standalone command) | Replaced by superpowers' phase boundaries. Adding both would create a 9-step pipeline. |
| "Tests are OPTIONAL" annotation | superpowers' TDD is mandatory. The hybrid keeps that discipline. |
| Single-agent `implement` command | superpowers uses multi-subagent dispatch with two-stage review. |
| Standalone slash commands | superpowers dispatches skills at the right phase boundary, not on user demand. |

So the hybrid is **not** "spec-kit + obra bolted together". It's
"obra's pipeline, with spec-kit's **spec-quality** tools grafted into
the phases where they help".

## When to use which tool

### Use **obra/superpowers** alone if:
- Your project already has a good written spec process
- You need multi-subagent dispatch but don't care about spec structure
- You're a small team / single contributor and discipline-by-LLM is
  enough

### Use **github/spec-kit** alone if:
- You work with a single IDE agent (Copilot / Claude Code / Cursor)
- Spec quality is your pain, not agent discipline
- You want the 30+ IDE integrations out of the box
- You're OK with tests being optional

### Use **this hybrid** if:
- Both: your specs are vague **and** your subagents go off the rails
- You run an agent system that loads skills from a directory
  (Hermes, OpenClaw, similar)
- You want spec quality **enforced** (gate) and discipline
  **enforced** (review)
- You're building software that needs to be auditable (the
  Constitution Check creates a paper trail)
- You can spare 15 minutes to set up the project constitution

### Use **neither** if:
- You're writing a one-off script
- You're doing pure exploration / spike
- You have a tight 1-hour deadline and can't afford a brainstorm
  session

## Where the hybrid will go next (v1.1+ roadmap)

| Capability | v1.0.0 | v1.1 candidate | Notes |
|---|:---:|:---:|---|
| Spec generation from natural language | 0 | Maybe | spec-kit's `__SPECKIT_COMMAND_SPECIFY__` is good at this; could graft it back |
| Multi-spec consistency check (spec A vs spec B) | 0 | 0 | Neither upstream has it; high-value |
| Constitution visualizer (this CLI ships as the example) | ✅ | ✅ | |
| Pre-commit hook that runs the Constitution Check | 0 | Maybe | Lower friction than full agent run |
| Web UI for browsing the constitution | 0 | 0 | Out of scope for a skill |
| Cross-session learning (memory of past amendments) | 0 | 0 | Both upstreams have it; hybrid doesn't yet |
| Auto-amendment proposal ("3 violations of principle II this month; suggest amendment") | 0 | 0 | Would be powerful; needs design |

## Methodology

The matrix above is **opinionated**. The scoring criteria were
chosen to reflect what a real engineering team would care about
(more 3s = more mechanical enforcement = less need for human
discipline). If you disagree with a specific cell:

- Open an issue / discussion
- Or amend the matrix in your fork

The "What's the hybrid doing differently" section is the
**load-bearing claim**: the hybrid is not a strict superset. If
you want spec-kit's `__SPECKIT_COMMAND_SPECIFY__` flow, fork the
hybrid and graft it in — the constitution-authoring and plan
gate remain useful independently.
