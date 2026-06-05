# Documentation Index — superpowers-spec-kit-hybrid v1.0.0

> **You are here.** This is the entry point for the 7-document set
> that explains the hybrid skill: what it is, why you need it, how to
> install it, and how to use it day-to-day.

---

## What this zip is

This is the **human-facing documentation** for the
`superpowers-spec-kit-hybrid` skill. It is meant to be read, not
installed. For the **installable skill** (which goes into
`~/.hermes/skills/superpowers/`), see
`superpowers-spec-kit-hybrid-v1.0.0.zip` (separate download).

The two zips are designed to be **downloaded and consumed
separately**:

- **This docs zip** → drop into `~/Documents/`, Notion, a team wiki,
  or share with collaborators who want to understand the skill
- **The skill zip** → install into `~/.hermes/skills/` for the agent
  to use

## The 7 documents

| # | File | Size | When to read it |
|---|---|---|---|
| 1 | `quickstart-tldr.md` | 3.9 KB | **First 5 minutes.** 1-page reference. If you read only one thing, read this. |
| 2 | `superpowers-spec-kit-hybrid-README.md` | 9.6 KB | **First 30 minutes.** English project overview, install, 5-phase pipeline, worked example. |
| 3 | `superpowers-spec-kit-hybrid-README-zh.md` | 9.4 KB | **First 30 minutes (中文).** Same as above, in Chinese. |
| 4 | `faq.md` | 12 KB | **When you have a specific question.** 10 common questions with short answers + links to long-form. |
| 5 | `constitution-deep-dive.md` | 12 KB | **When you're writing or amending your project's constitution.** Practical guide for humans. |
| 6 | `tool-capability-matrix.md` | 8.6 KB | **When you're choosing which tool to use.** obra vs spec-kit vs hybrid, 40 capabilities scored. |
| 7 | `INDEX.md` | this file | The file you're reading now. |

## Recommended reading order

For someone evaluating the skill for the first time:

1. **`quickstart-tldr.md`** — 5 minutes, get the gist
2. **`superpowers-spec-kit-hybrid-README-zh.md`** (or English) —
   15 minutes, get the full story
3. **Install the skill zip** and run the worked example to verify
   it works for you
4. **`faq.md`** — read as questions come up
5. **`constitution-deep-dive.md`** + **`tool-capability-matrix.md`** —
   read when you're ready to commit to using it

## If you only have 5 minutes

Read `quickstart-tldr.md`. It has the install commands, the 5-phase
pipeline diagram, the constitution starter pack, and a "where to look
next" table.

## If you only have 30 minutes

Read `quickstart-tldr.md` then `superpowers-spec-kit-hybrid-README.md`
(or Chinese). You'll know what the skill does, why, and how to
install it. You can defer deep-dive and matrix until you actually need
them.

## If you're writing a constitution for your project

Read `constitution-deep-dive.md` first. It has:

- The 4 rules that actually matter (3-5 principles, enforceability,
  NON-NEGOTIABLE real meaning, versioning)
- A copy-paste 5-principle starter pack
- 4 anti-patterns to avoid
- A real amendment walkthrough (v1.0.0 → v1.1.0)
- "What the constitution is NOT" (4 explicit boundaries)

## If you're deciding between obra, spec-kit, and hybrid

Read `tool-capability-matrix.md`. It has:

- 40 capability rows × 3 tools, scored 0-3
- An explicit list of 4 spec-kit behaviors the hybrid deliberately
  drops (and why)
- A decision tree for "which tool for which situation"
- v1.1+ roadmap candidates

## If you have a specific question

`faq.md` has 10 of the most common questions, organised into 5
basics + 5 advanced. Each question has a short answer, a long
explanation, and a "see also" link to the relevant long-form doc.

## If you don't see your question

The 9 in-skill references at `~/.hermes/skills/superpowers/references/`
cover implementation details (subagent dispatch, TDD, debugging,
branch finishing, plan-template pitfalls, etc.). They're not in this
docs zip because they're **agent-facing**, not human-facing.

## How this documentation is maintained

- **Source of truth:** the v1.0.0 release of the skill
- **License:** MIT (same as the skill)
- **Bumping:** when the skill ships v1.1.0, this docs zip will get
  a v1.1.0 companion. Don't expect v1.0.0 docs to track ongoing
  development.
- **Provenance:** see `CHANGELOG.md` inside the skill zip for what
  came from where.
