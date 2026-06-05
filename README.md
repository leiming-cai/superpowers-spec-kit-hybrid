# superpowers-spec-kit-hybrid

> **A spec-first, TDD-driven, subagent-coordinated software development
> workflow** — combining the subagent discipline of
> [obra/superpowers](https://github.com/obra/superpowers) with the
> spec-quality tools of [github/spec-kit](https://github.com/github/spec-kit).

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version: 1.0.0](https://img.shields.io/badge/version-1.0.0-green.svg)](CHANGELOG.md)
[![Example: 8/8 tests pass](https://img.shields.io/badge/example-8%2F8%20tests-brightgreen.svg)](examples/constitution-inspector/)

A drop-in replacement for the `superpowers` skill that any agent
system (Hermes / OpenClaw / similar) loads from a directory. It
activates automatically on coding tasks and walks you through five
phases:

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

---

## 📦 Install

### 1. Download a release

| What you want | File | Size |
|---|---|---|
| The installable skill | [`releases/v1.0.0/superpowers-spec-kit-hybrid-v1.0.0.zip`](releases/v1.0.0/) | 48 KB |
| Just the documentation | [`releases/v1.0.0/superpowers-spec-kit-hybrid-docs-v1.0.0.zip`](releases/v1.0.0/) | 27 KB |

Or grab the latest from the [Releases](../../releases) page.

### 2. Install into your skills directory

```bash
# For Hermes / OpenClaw (the canonical install)
unzip superpowers-spec-kit-hybrid-v1.0.0.zip -d /tmp/sp-install
mv /tmp/sp-install/superpowers ~/.hermes/skills/superpowers

# Verify with the worked example
cd ~/.hermes/skills/superpowers/examples/constitution-inspector
python3 -m pip install -e .
python3 -m pytest tests/ -v   # expect: 8 passed
```

For other agent systems (Cline / Cursor / Claude Code / etc.) or
partial installs, see [`INSTALL.md`](INSTALL.md).

---

## 📚 Documentation

Read in this order if you're new:

1. **[`docs/quickstart-tldr.md`](docs/quickstart-tldr.md)** — 1-page
   reference (3.9 KB, 5 minutes)
2. **[`docs/superpowers-spec-kit-hybrid-README.md`](docs/superpowers-spec-kit-hybrid-README.md)**
   or [中文版](docs/superpowers-spec-kit-hybrid-README-zh.md) —
   full project overview (9-10 KB, 15 minutes)
3. **[`docs/faq.md`](docs/faq.md)** — 10 common questions
4. **[`docs/constitution-deep-dive.md`](docs/constitution-deep-dive.md)**
   — how to write a project constitution
5. **[`docs/tool-capability-matrix.md`](docs/tool-capability-matrix.md)**
   — obra vs spec-kit vs hybrid, 40 capabilities scored

The full entry point is [`docs/INDEX.md`](docs/INDEX.md).

---

## 🧪 Worked example

This repo ships with a complete, runnable example in
[`examples/constitution-inspector/`](examples/constitution-inspector/):
a small Python CLI that reads a project's
`.specify/memory/constitution.md` and prints the version + principle
list in human or JSON format.

```bash
cd examples/constitution-inspector
python3 -m pip install -e .
constitution-inspect              # human format
constitution-inspect --format json
python3 -m pytest tests/ -v      # 8/8 tests
```

The example was used to validate v1.0.0 itself, and its artifacts
(constitution, design doc, plan, source, tests) are all included
verbatim.

---

## 🏗️ Repository layout

```
.
├── README.md                        ← you are here
├── CHANGELOG.md                     ← version history + provenance
├── INSTALL.md                       ← install for Hermes / OpenClaw / other
├── LICENSE                          ← MIT (obra + spec-kit dual attribution)
├── .gitignore
├── docs/                            ← 7 markdown docs (human-facing)
│   ├── INDEX.md
│   ├── quickstart-tldr.md
│   ├── superpowers-spec-kit-hybrid-README.md
│   ├── superpowers-spec-kit-hybrid-README-zh.md
│   ├── faq.md
│   ├── constitution-deep-dive.md
│   └── tool-capability-matrix.md
├── skill/                           ← installable skill (source of truth)
│   └── superpowers/                 ← drop into ~/.hermes/skills/superpowers
│       ├── SKILL.md
│       ├── CHANGELOG.md
│       ├── INSTALL.md
│       ├── LICENSE
│       ├── templates/
│       ├── references/
│       └── examples/constitution-inspector/
├── examples/                        ← worked example, separate from skill/
│   └── constitution-inspector/      ← same content as skill/.../examples/, kept here for visibility
└── releases/                        ← pre-built zips
    └── v1.0.0/
        ├── superpowers-spec-kit-hybrid-v1.0.0.zip
        └── superpowers-spec-kit-hybrid-docs-v1.0.0.zip
```

---

## 🤝 Provenance & licensing

This skill combines two MIT-licensed open-source works:

- **[obra/superpowers](https://github.com/obra/superpowers)** —
  original 5-phase pipeline
- **[github/spec-kit](https://github.com/github/spec-kit)** (Sept
  2025) — the spec-quality tools

See [`CHANGELOG.md`](CHANGELOG.md) for the full provenance table and
what was grafted, what was changed, what was inherited unchanged.

## Versioning

SemVer. v1.0.0 is the first release. See [`CHANGELOG.md`](CHANGELOG.md)
for what changed and what's planned for future versions.

## Contributing / feedback

The skill lives at `~/.hermes/skills/superpowers/` after install.
Edit Markdown files in place; the agent picks up changes on next
load. For amendments to your **project's** constitution (not this
skill's), follow the governance in
[`docs/constitution-deep-dive.md`](docs/constitution-deep-dive.md).
