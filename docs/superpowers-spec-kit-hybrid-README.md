# superpowers-spec-kit-hybrid

> **A spec-first, TDD-driven, subagent-coordinated software development
> workflow** — combining the subagent discipline of
> [obra/superpowers](https://github.com/obra/superpowers) with the
> spec-quality tools of [github/spec-kit](https://github.com/github/spec-kit).

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version: 1.0.0](https://img.shields.io/badge/version-1.0.0-green.svg)](CHANGELOG.md)
[![Example: 8/8 tests pass](https://img.shields.io/badge/example-8%2F8%20tests-brightgreen.svg)](examples/constitution-inspector/)

---

## What is this?

A drop-in replacement for the `superpowers` skill that any agent system
(Hermes / OpenClaw / similar) loads from a directory. It activates
automatically on coding tasks and walks you through five phases:

```
Idea → Brainstorm → Plan → Subagent-Driven Build (TDD) → Code Review → Finish
         │            │
         │            └─ Constitution Check (hard gate, grafted from Spec Kit)
         └─ 12-category taxonomy + 5-question cap (grafted from Spec Kit)
```

The original `superpowers` answers *"how do I keep subagents on the
rails?"* — the 5-phase pipeline, TDD mandatory, two-stage review.

[Spec Kit](https://github.com/github/spec-kit) answers *"how do I keep
specs from being vague?"* — the 12-category ambiguity scan, the
Constitution Check, the Clarifications section.

This hybrid answers both.

## Why?

A spec is only as good as the agent's discipline to follow it. An
agent's discipline is only as good as the spec it has to follow. The
two problems have to be solved together.

Neither upstream tool, on its own, does both:

| Tool | Spec quality | Subagent discipline |
|---|---|---|
| `obra/superpowers` | LLM-self-policed (open-ended brainstorm, no quantified spec) | ✅ Two-stage review, TDD mandatory |
| `github/spec-kit` | ✅ 12-category scan, 5-question cap, Constitution Check | Single-agent execution, tests optional |
| **This hybrid** | ✅ Inherited from Spec Kit | ✅ Inherited from superpowers |

## What's in the box

```
superpowers-spec-kit-hybrid-v1.0.0.zip   ← 48 KB, 39 files, MIT licensed
└── superpowers/
    ├── SKILL.md                          Main entry point
    ├── CHANGELOG.md                      v1.0.0 release notes + provenance
    ├── INSTALL.md                        Install for Hermes / OpenClaw / other agents
    ├── LICENSE                           MIT (obra + spec-kit dual attribution)
    ├── templates/
    │   └── constitution-template.md      Project constitution starter
    ├── references/
    │   ├── brainstorming.md              +12-category taxonomy, 5-question cap
    │   ├── writing-plans.md              +Constitution Check hard gate
    │   ├── subagent-development.md       +PROJECT CONSTITUTION in dispatch
    │   ├── tdd.md                        (unchanged from obra)
    │   ├── systematic-debugging.md       (unchanged from obra)
    │   ├── finishing-branch.md           (unchanged from obra)
    │   ├── constitution-authoring.md     NEW — how to write a project constitution
    │   ├── plan-template-pitfalls.md     NEW — 3 env-shaped plan gaps to check
    │   └── examples/
    │       └── constitution-inspector.md Walkthrough of the worked example
    └── examples/
        └── constitution-inspector/       Full runnable project, 8/8 tests pass
            ├── README.md
            ├── .specify/memory/constitution.md
            ├── docs/plans/{design,plan}.md
            ├── src/constitution_inspector/{__init__,parser,renderer,cli}.py
            ├── tests/{conftest,test_parser,test_renderer,test_cli,test_smoke}.py
            └── pyproject.toml
```

## Install

### For Hermes / OpenClaw (the canonical path)

```bash
unzip superpowers-spec-kit-hybrid-v1.0.0.zip -d /tmp/sp-install
mv /tmp/sp-install/superpowers ~/.hermes/skills/superpowers
```

Verify:

```bash
cd ~/.hermes/skills/superpowers/examples/constitution-inspector
python3 -m pip install -e .            # one-time
python3 -m pytest tests/ -v            # expect: 8 passed
```

### For other agent systems

See [`INSTALL.md`](INSTALL.md) Path B for Cline / Cursor / Claude Code /
etc. This skill is plain Markdown — any agent that reads `SKILL.md`
as a system prompt addition can use it.

## How it works (the 5-phase pipeline)

### Phase 1: Brainstorming

**Before writing any code**, the agent:

1. Explores the project context (files, docs, recent commits)
2. Checks for / creates the project constitution at
   `.specify/memory/constitution.md`
3. Runs a **12-category ambiguity scan** to identify underspecified
   areas (Functional Scope, Security, NFRs, Data Model, …)
4. Asks **at most 5 high-impact clarifying questions** (multiple
   choice, recommended answer included), prioritised by
   Impact × Uncertainty
5. Proposes 2–3 approaches with trade-offs
6. Writes a design doc with a `## Clarifications` section that grows
   as questions are answered

**Hard gate:** no code is written until the design is approved.

### Phase 2: Writing Plans

For every plan, the agent:

1. Loads the design doc + Clarifications + project constitution
2. Runs a **Constitution Check** — every principle is declared PASS or
   justified-violation. Violations of NON-NEGOTIABLE principles block
   the plan entirely
3. Writes a task-by-task plan; each task = 2–5 minutes with full TDD
   steps (write failing test → confirm red → implement → confirm green
   → commit)
4. **Re-runs the Constitution Check** post-writing

**Hard gate:** no subagent is dispatched until the plan passes.

### Phase 3: Subagent-Driven Build

For each task, the agent dispatches:

1. An **implementer subagent** with task text + plan file +
   **constitution** in its context
2. A **spec-reviewer subagent** — confirms the code matches the spec
3. A **code-quality reviewer subagent** — DRY, YAGNI, no dead code

TDD is mandatory in every task. If the implementer subagent
encounters an ambiguity the plan doesn't resolve, it **stops and
reports back** rather than guessing.

### Phase 4: Systematic Debugging

For bugs, test failures, or unexpected behaviour, the agent follows
4 phases: Root Cause → Pattern Analysis → Hypothesis + Testing → Fix +
Verification. **No fix without root-cause investigation first.**

### Phase 5: Finishing a Branch

After all tests pass, the agent offers 4 options:

1. Merge to base locally
2. Push and create a Pull Request
3. Keep the branch as-is
4. Discard the work (with confirmation)

## A real example: constitution-inspector CLI

The zip ships with a complete, runnable example: a small Python CLI
that reads a project's `.specify/memory/constitution.md` and prints
the version + principle list in human or JSON format.

**The end-to-end demo was used to validate v1.0.0 itself**, and its
artifacts (constitution, design doc, plan, source, tests) are all
included verbatim in `examples/constitution-inspector/`. Run it once
to see what "good" looks like across all 5 pipeline stages.

### Quick run

```bash
cd examples/constitution-inspector
python3 -m pip install -e .
constitution-inspect                     # human format
constitution-inspect --format json       # machine-readable
python3 -m pytest tests/ -v              # 8/8 tests
```

### Example output

```
$ constitution-inspect
Constitution v1.0.0

 [NON-NEGOTIABLE] I. Test-First
 II. CLI Interface
 III. Library-First
 IV. Simplicity
 V. Spec-First
```

## Verification (what was tested)

| Check | Result |
|---|---|
| Worked example: 8/8 tests | ✅ PASS |
| Worked example: 5/5 Constitution principles | ✅ PASS |
| Worked example: 4/4 D-Q5 success criteria | ✅ PASS |
| Worked example: installable via `pip install -e .` | ✅ |
| All markdown cross-references resolve | ✅ |
| Zip integrity (`unzip -t`) | ✅ |
| No `__pycache__` / `.pytest_cache` pollution | ✅ |
| Plan-template pitfalls documented for future plans | ✅ 3 pitfalls captured |

## An insight from building this

When the hybrid skill was first used end-to-end on a real project
(this constitution-inspector CLI), the agent **automatically
generated** two new reference files that didn't exist in either
upstream tool:

- `references/plan-template-pitfalls.md` — distilled from 3
  environment-shaped plan gaps that bit the demo
- `references/examples/constitution-inspector.md` — walkthrough of
  the demo

This is the skill working as intended: it captures lessons from use
and propagates them into the next plan writer's checklist. The hybrid
pipeline has a **feedback loop** that neither obra nor spec-kit has in
isolation.

## Provenance & licensing

This skill combines two MIT-licensed open-source works:

- **[obra/superpowers](https://github.com/obra/superpowers)** —
  original 5-phase pipeline. TDD, systematic-debugging, and
  finishing-branch references are unchanged from obra.
- **[github/spec-kit](https://github.com/github/spec-kit)** (Sept
  2025) — the spec-quality tools. Constitution template and
  constitution-authoring are derived from Spec Kit under MIT.

Full attribution in [`CHANGELOG.md`](CHANGELOG.md).

## Versioning

SemVer. v1.0.0 is the first release. See [`CHANGELOG.md`](CHANGELOG.md)
for what changed in 1.0.0 and what's planned for future versions.

## Contributing / feedback

The skill lives at `~/.hermes/skills/superpowers/` after install.
Edit Markdown files in place; the agent picks up changes on next
load. For amendments to the **project constitution** (a different
file at `.specify/memory/constitution.md` of *your* project), follow
the version-bump + explicit-approval governance in
`references/constitution-authoring.md`.
