# Install: superpowers-spec-kit-hybrid v1.0.0

> A drop-in replacement for the `superpowers` skill in any agent system
> that loads skills from a directory (Hermes / OpenClaw / similar).
> Adds Spec Kit's spec-quality tools (12-category taxonomy, 5-question
> cap, Clarifications section, Constitution Check hard gate) to
> superpowers' subagent-discipline workflow.

## What's in the box

```
superpowers/
├── SKILL.md                    # Main entry point (frontmatter + 5-phase pipeline)
├── CHANGELOG.md                # Provenance: what came from where, with dates
├── INSTALL.md                  # This file
├── LICENSE                     # MIT (inherited from obra/superpowers + Spec Kit)
├── templates/
│   └── constitution-template.md
├── references/
│   ├── brainstorming.md        # +12-category taxonomy, 5-question cap
│   ├── writing-plans.md        # +Constitution Check gate
│   ├── subagent-development.md # +PROJECT CONSTITUTION in dispatch prompt
│   ├── tdd.md                  # (unchanged from obra)
│   ├── systematic-debugging.md # (unchanged from obra)
│   ├── finishing-branch.md     # (unchanged from obra)
│   ├── constitution-authoring.md  # NEW — how to write a project constitution
│   ├── plan-template-pitfalls.md  # NEW — 3 env-shaped plan gaps to check first
│   └── examples/
│       └── constitution-inspector.md  # Walkthrough of the worked example
└── examples/
    └── constitution-inspector/  # Full runnable project (8/8 tests PASS)
        ├── README.md
        ├── .specify/memory/constitution.md
        ├── docs/plans/2026-06-05-constitution-inspector-{design,plan}.md
        ├── src/constitution_inspector/{__init__,parser,renderer,cli}.py
        ├── tests/{conftest,test_parser,test_renderer,test_cli,test_smoke}.py
        └── pyproject.toml
```

## Install paths

### Path A: Hermes / OpenClaw (drop into `~/.hermes/skills/`)

This is the **canonical install** for the system this skill was built in.

```bash
# 1. Locate your Hermes skills directory
HERMES_SKILLS="${HERMES_HOME:-$HOME/.hermes}/skills"

# 2. Unzip into a scratch location
unzip superpowers-spec-kit-hybrid-v1.0.0.zip -d /tmp/sp-install

# 3. Replace (or back up) the existing superpowers skill
if [ -d "$HERMES_SKILLS/superpowers" ]; then
  mv "$HERMES_SKILLS/superpowers" "$HERMES_SKILLS/superpowers.bak.$(date +%s)"
fi
mv /tmp/sp-install/superpowers "$HERMES_SKILLS/superpowers"

# 4. Verify
ls "$HERMES_SKILLS/superpowers/SKILL.md"
hermes skill list 2>/dev/null | grep -i superpowers  # if your CLI supports it
```

After install, any `skill_view('superpowers')` or auto-load on coding
triggers will get the hybrid version.

### Path B: Other agent systems (Cline / Cursor / Claude Code / etc.)

This skill is plain Markdown — it works in any agent that reads
`SKILL.md` as a system prompt addition. Two patterns:

**B1. Single-skill install** — drop the unzipped `superpowers/`
directory wherever your agent reads skills from. Consult your agent's
docs for the exact path (e.g. `.claude/skills/`, `.cursor/rules/`,
`~/.config/your-agent/prompts/`).

**B2. Use the SPEC-KIT and OBRA-SUPERPOWERS parts separately** — if
your agent already has superpowers installed and you only want the
Spec Kit additions, copy just these files:

- `templates/constitution-template.md`
- `references/constitution-authoring.md`
- `references/plan-template-pitfalls.md`
- The "What was grafted" section of `SKILL.md` (paste it into your
  existing superpowers `SKILL.md`)
- The new "12-category taxonomy" + "5-question cap" sections of
  `references/brainstorming.md`
- The new "Constitution Check" sections of `references/writing-plans.md`

## Post-install verification

```bash
# 1. Skill is reachable
ls ~/.hermes/skills/superpowers/SKILL.md   # file exists

# 2. Frontmatter parses
head -20 ~/.hermes/skills/superpowers/SKILL.md  # see YAML frontmatter

# 3. Worked example runs
cd ~/.hermes/skills/superpowers/examples/constitution-inspector
python3 -m pip install -e .  # one-time
python3 -m pytest tests/ -v  # expect: 8 passed
```

## Provenance & licensing

This skill combines two MIT-licensed open-source works:

- **[obra/superpowers](https://github.com/obra/superpowers)** — the
  original 5-phase pipeline (Brainstorm → Plan → Subagent Build →
  Debug → Finish). All five `references/*.md` files for TDD,
  systematic-debugging, and finishing-branch are unchanged from obra.
- **[github/spec-kit](https://github.com/github/spec-kit)** — the
  Spec-Driven Development toolkit (Sept 2025). Three components
  grafted: 12-category ambiguity taxonomy, 5-question cap,
  Clarifications increment-update pattern, and Constitution Check
  hard gate.

The new files (`templates/constitution-template.md`,
`references/constitution-authoring.md`,
`references/plan-template-pitfalls.md`) are derived from Spec Kit
templates under MIT.

Full attribution in `CHANGELOG.md`.

## Versioning

This is **v1.0.0**. SemVer rules:

- **MAJOR** — breaking change to the 5-phase Pipeline shape, or
  removal of a grafted Spec Kit component
- **MINOR** — new grafted component, new reference file, new example
- **PATCH** — typo fix, clarification, link fix, wording polish

When amending, bump the version in **3 places**: `SKILL.md`
description, `INSTALL.md` filename + header, and `CHANGELOG.md`.

## Support

Issues with the skill itself (not with the example) belong in the
distribution channel you got this from (chat, email, internal repo,
etc.). The example's `tests/` are the canonical regression test
suite — if they break after a skill edit, that's the bug report.
