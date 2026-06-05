# Changelog — superpowers-spec-kit-hybrid

All notable changes to this skill are documented here. The format is
based on [Keep a Changelog](https://keepachangelog.com/), and this
project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.0] — 2026-06-05

The first release of the hybrid skill, combining the subagent-
discipline workflow from `obra/superpowers` with the spec-quality
tools from `github/spec-kit`.

### What's in this release

- 5-phase Pipeline (Brainstorm → Plan → Subagent Build → Debug → Finish)
- 12-category ambiguity taxonomy (drives question selection in brainstorm)
- 5-question cap per brainstorm session (with priority-by-Impact)
- `## Clarifications` increment-update section in design docs
- Project Constitution file (`.specify/memory/constitution.md`)
- Constitution Check (hard gate) before any subagent dispatch
- Constitution injected into implementer subagent prompt
- One complete worked example (constitution-inspector, 8/8 tests PASS)

### Repository contents

- `README.md` — repository landing page
- `INSTALL.md` — install for Hermes / OpenClaw / other agent systems
- `docs/` — 7 human-facing markdown documents (entry: `docs/INDEX.md`)
- `skill/` — the installable skill, source of truth (drop into
  `~/.hermes/skills/superpowers/`)
- `examples/constitution-inspector/` — worked example, kept at repo
  root for visibility
- `releases/v1.0.0/` — pre-built zips for download

### Provenance

| Component | Source | License | What changed |
|---|---|---|---|
| `references/tdd.md` | obra/superpowers | MIT | Unchanged |
| `references/systematic-debugging.md` | obra/superpowers | MIT | Unchanged |
| `references/finishing-branch.md` | obra/superpowers | MIT | Unchanged |
| `SKILL.md` (5-phase Pipeline shape) | obra/superpowers | MIT | Frontmatter adds `linked_files`; Pipeline diagram marks grafted components; Phase 1/2 summaries updated to reference 12-category taxonomy, 5-question cap, Clarifications section, Constitution Check; OpenClaw dispatch template adds `Constitution` field; new "What was grafted from Spec Kit" table; Key Principles adds Constitution Check bullet |
| `references/brainstorming.md` | obra/superpowers + spec-kit | MIT | Added 12-category taxonomy checklist (Step 3), 5-question cap (Step 4), Spec Kit multi-choice question format, `## Clarifications` increment-update pattern, "Relationship to Spec Kit" provenance table |
| `references/writing-plans.md` | obra/superpowers + spec-kit | MIT | Added "Constitution Check (hard gate)" before task list; required plan header line referencing constitution; re-run Constitution Check post-writing; Complexity Tracking table for justified violations |
| `references/subagent-development.md` | obra/superpowers | MIT | Implementer subagent prompt template adds `PROJECT CONSTITUTION` field; constraints add "STOP and report back if ambiguity"; report adds "which constitution principles you touched" |
| `templates/constitution-template.md` | github/spec-kit | MIT | New file. Direct adaptation of Spec Kit's `constitution-template.md` |
| `references/constitution-authoring.md` | github/spec-kit + superpowers | MIT | New file. Synthesises Spec Kit's `constitution.md` slash command with superpowers' brainstorming + writing-plans context |
| `references/plan-template-pitfalls.md` | self-generated during v1.0.0 demo | MIT | New file. Distilled from 3 environment-shaped plan gaps that surfaced during the end-to-end constitution-inspector demo |
| `references/examples/constitution-inspector.md` | self-generated during v1.0.0 demo | MIT | New file. Walkthrough of the worked example |
| `examples/constitution-inspector/` | self-generated during v1.0.0 demo | MIT | New directory. Complete runnable project |

### What was NOT included (and why)

From Spec Kit:

- The 5-command flow (`__SPECKIT_COMMAND_SPECIFY__` etc.) — replaced
  by superpowers' phase boundaries. Adding both would create a
  9-step pipeline.
- "Tests are OPTIONAL" annotation — superpowers' TDD is mandatory.
- Single-agent `implement` command — superpowers uses multi-subagent
  dispatch with two-stage review.
- 30+ AI agent integration list — out of scope; superpowers is
  agent-system-agnostic.

From obra/superpowers:

- (Nothing removed. The 5-phase Pipeline shape, including TDD
  mandatory and double-stage review, is preserved.)

### How the 1.0.0 demo validated the release

- 1 brainstorm session (12-category scan + 5 questions answered + 2
  deferred)
- 1 design doc with `## Clarifications` section
- 1 plan doc with Constitution Check (PRE) + 5 TDD tasks + re-run
  Constitution Check (POST)
- 5 TDD tasks, each red→green→commit
- 8 unit + integration + smoke tests, all PASS
- 1 finishing-branch merge (`--no-ff`, then `branch -d`)
- 3 environment-shaped plan gaps surfaced and committed as patches
  (Python version downgrade, conftest.py for sys.path, explicit
  PYTHONPATH in subprocess tests)
- 0 untracked deviations from the 5-phase Pipeline

### Notable insight from the demo

When the hybrid skill was used for the first time on a real project
(this constitution-inspector CLI), the agent automatically generated
two new reference files that didn't exist in either obra or spec-kit:

- `references/plan-template-pitfalls.md` — distilled from 3 plan
  gaps that bit the demo
- `references/examples/constitution-inspector.md` — walkthrough of
  the demo

This is the skill working as intended: it captures lessons from use
and propagates them into the next plan writer's checklist. The
hybrid pipeline has a **feedback loop** that neither obra nor
spec-kit had in isolation.

## Future versions

Roadmap items, in no particular order:

- Add a `--check` subcommand to the constitution-inspector example
  (Deferred D-Q7 from the brainstorm)
- Add an `amendment` slash command template
- Add a non-Python example (Node / Rust) to prove the pipeline is
  language-agnostic
- Bump to 1.1.0 if `plan-template-pitfalls.md` grows past ~10
  pitfalls (consider promoting to template body)
