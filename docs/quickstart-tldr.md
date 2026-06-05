# Quickstart TL;DR — superpowers-spec-kit-hybrid v1.0.0

> **1-page reference.** For everything else, see the 5 docs below.

## Install (3 commands)

```bash
unzip superpowers-spec-kit-hybrid-v1.0.0.zip -d /tmp/sp-install
mv /tmp/sp-install/superpowers ~/.hermes/skills/superpowers
# verify: cd ~/.hermes/skills/superpowers/examples/constitution-inspector
# && pip install -e . && pytest tests/ -v  →  expect 8 passed
```

## The 5-phase pipeline

```
Brainstorm ─12-cat scan + 5 Q cap──→ Plan ─Constitution Check gate──→
Subagent Build (TDD, 2-stage review) ─→ Debug (4-phase) ─→ Finish
```

## When to use

| You have... | Use... |
|---|---|
| Vague spec + subagent going off rails | **Hybrid** ← you're here |
| Just spec quality issues | spec-kit |
| Just subagent discipline issues | obra/superpowers |
| 1-hour deadline or throwaway script | nothing |

## Constitution (the 1 thing you must write)

`/your-project/.specify/memory/constitution.md` — **3 to 5 principles**,
**at least 1 NON-NEGOTIABLE**, version it like code.

5-principle starter pack (copy this):

```
I. Test-First (NON-NEGOTIABLE) — TDD: failing test → red → impl → green → commit
II. Library-First              — every feature starts as a standalone library
III. CLI Interface             — stdio protocol, --json support
IV. Simplicity (YAGNI)         — start simple, justify complexity
V. Spec-First                  — design doc with ## Clarifications before code
```

## The 4 hard gates (where the workflow blocks)

1. **Brainstorm → Plan:** no code without approved design
2. **Plan → Subagent:** every plan passes Constitution Check (NON-NEGOTIABLE
   principles are blockers)
3. **Task → Next task:** failing test observed before implementation
4. **All done → Merge:** tests PASS + Constitution Check + cleanup

## Amendment cheat sheet

```diff
- **Version**: 1.0.0      + **Version**: 1.1.0
- **Last Amended**: ...    + **Last Amended**: 2026-07-15
                          + (Amendment 1.1.0: added coverage threshold.
                          +  Approved by: alice, bob. Migration: add
                          +  pytest-cov to CI.)
```

Bump version, document rationale, get explicit approval, plan migration.

## What's in the box

| File | Size | Purpose |
|---|---|---|
| `superpowers-spec-kit-hybrid-v1.0.0.zip` | 48 KB | Installable skill + worked example |
| `superpowers-spec-kit-hybrid-README.md` | 9.6 KB | English project overview |
| `superpowers-spec-kit-hybrid-README-zh.md` | 9.4 KB | 中文项目门面 |
| `constitution-deep-dive.md` | 12 KB | How to write a project constitution |
| `tool-capability-matrix.md` | 8.6 KB | obra vs spec-kit vs hybrid (40 capabilities) |
| `quickstart-tldr.md` | this file | 1-page reference |
| `faq.md` | — | Common questions |

## 3 things to remember

1. **NON-NEGOTIABLE means NON-NEGOTIABLE.** If you mark it, the
   reviewer will reject plans that violate it. If you want exceptions,
   amend the constitution.
2. **Tests are mandatory, not optional.** Spec-kit makes them optional;
   hybrid keeps obra's discipline. Every task = red → green → commit.
3. **The constitution is a contract, not a poster.** Version it,
   amend it explicitly, never silently.

## When you get stuck

| Symptom | Read first |
|---|---|
| "My plan failed Constitution Check" | `constitution-deep-dive.md` Rule 2 + Complexity Tracking |
| "Subagent went off the rails" | `references/subagent-development.md` (in the skill) |
| "Tests fail with ModuleNotFoundError" | `references/plan-template-pitfalls.md` (in the skill) |
| "Spec Kit is better; can I install it instead?" | `tool-capability-matrix.md` "When to use which" |
| "I need 12 principles" | `constitution-deep-dive.md` Rule 1 + Anti-pattern 1 |
| "Constitution is 1 year old" | `constitution-deep-dive.md` "When it needs to grow" |

---

*End of TL;DR. Full docs in the zip's `CHANGELOG.md` / `INSTALL.md` /
`references/`, or in the standalone docs alongside this file.*
