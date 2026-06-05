# How to Write a Project Constitution — A Deep Dive

> **A practitioner's guide for humans who maintain the constitution**
> `.specify/memory/constitution.md` of their project.
>
> This document is the long-form companion to
> `references/constitution-authoring.md` (which is the agent-facing
> reference inside the superpowers skill). Here we focus on **what
> actually works in practice**, with anti-patterns and a worked
> amendment example.

---

## Why this document exists

The constitution is a 30-50 line Markdown file with **3-5 principles
that shape your day-to-day decisions**. In theory, writing one takes
15 minutes. In practice, teams either:

- Write a 200-line document nobody reads (over-engineered)
- Write 1 vague principle and call it a day (under-engineered)
- Write 3 principles, then amend them quietly without governance
  (broken contract)
- Skip the constitution entirely and rely on LLM common sense
  (no enforcement)

This guide helps you write a constitution that **actually shapes your
work** without becoming ceremony.

## The 4 rules that matter

### Rule 1: 3-5 principles, not 20

Pick the principles that **change your day-to-day decisions**. The
test for "should this be a principle":

> *If two engineers would make different decisions about a feature
> and the constitution does NOT resolve the disagreement, this
> principle is missing.*

If you find yourself wanting to write a 10th principle, ask: "Has a
real decision been blocked by this absence?" If no, cut it.

**Concrete example:** "Always use TypeScript strict mode" is **not** a
principle. It's a tooling choice. If you want it enforced, put it in
`tsconfig.json`, not in the constitution. Principles are about
**judgement calls**, not mechanical settings.

### Rule 2: Each principle must be **enforceable**

A principle that can't be checked is decoration. There are three
levels of enforceability:

| Level | What it looks like | How you check |
|---|---|---|
| **Gate** | "TDD is NON-NEGOTIABLE" | Constitution Check table; reviewer rejects plan with "no failing test" |
| **Convention** | "Prefer functional components in React" | Code review notes; not blocking |
| **Aspiration** | "Aim for clean abstractions" | Nothing checks this; ignore |

A constitution with all 3 levels is fine. A constitution with only
aspirations is useless. Aim for **at least 1 Gate** (NON-NEGOTIABLE)
in the constitution — that's the principle you will not let anyone
violate.

### Rule 3: NON-NEGOTIABLE means NON-NEGOTIABLE

When you mark a principle as NON-NEGOTIABLE:

- You are committing to block **every** plan that violates it
- The reviewer subagent is empowered to reject without negotiation
- The only way to change behaviour is to **amend the constitution
  with a version bump**, not to grant a one-time exception

If you mark something NON-NEGOTIABLE but routinely grant exceptions,
you've destroyed the trust mechanism. Either escalate violations to
amendments (and bump the version), or downgrade the principle to a
convention.

### Rule 4: Version it like code

Every amendment is:

```diff
- ### III. Test-First (NON-NEGOTIABLE)
- TDD is mandatory...
+ ### III. Test-First (NON-NEGOTIABLE)
+ TDD is mandatory...
+ Coverage threshold: 80% for production code.
+ (Amendment 1.1.0, 2026-07-15: added coverage threshold.
+  Approved by: alice, bob, carol. Migration: add pytest-cov to CI.)
```

Bump the version. Document the rationale. Get explicit approval from
**the people whose work it constrains**. Don't try to slip amendments
in.

## The 5-principle starter pack

If you have no constitution yet, copy this and adjust:

```markdown
# [Your Project] Constitution

## Core Principles

### I. Test-First (NON-NEGOTIABLE)
TDD mandatory: failing test → confirmed red → minimal implementation →
confirmed green → commit. No production code without a failing test
first. Delete any code written before its test.

### II. Library-First
Every feature starts as a standalone library. Libraries are
self-contained, independently testable, documented. Clear purpose
required — no organizational-only libraries ("utils" without a job).

### III. CLI Interface
Every library exposes its functionality via CLI. Text I/O protocol:
stdin/args → stdout, errors → stderr. Support both human-readable
and JSON output (`--json` flag).

### IV. Simplicity (YAGNI)
Start simple. No speculative features, no premature abstractions.
Complexity must be justified in a `Complexity Tracking` table inside
the plan.

### V. Spec-First
Every feature has a written design doc + clarifications before code
is written. Design docs live in `docs/plans/YYYY-MM-DD-<topic>-design.md`.

---

## Additional Constraints

[Optional: tech stack locks, security baselines, performance budgets]

## Development Workflow

[Optional: branch naming, commit format, PR template, review SLA]

## Governance

- Constitution supersedes all other practices.
- Amendments require: (1) documented change, (2) explicit approval,
  (3) version bump.
- Every plan must include a Constitution Check section.
- NON-NEGOTIABLE principle violations are blockers; other violations
  require a `Complexity Tracking` table entry.

---

**Version**: 1.0.0
**Ratified**: [today's date]
**Last Amended**: [today's date]
```

**Why these 5?**
- Test-First → forces quality discipline
- Library-First → forces modular design
- CLI Interface → forces testable boundaries
- Simplicity → protects against gold-plating
- Spec-First → protects against undocumented work

**Why no more?** Anything beyond these 5 should either be a
**Constraint** (concrete tooling choice, not a principle) or a
**Workflow** rule (process, not philosophy).

## Anti-patterns

### Anti-pattern 1: The "Every Best Practice" constitution

```markdown
❌ BAD
### I. Code Quality
We strive for high code quality...
### II. Security
Security is important...
### III. Performance
Performance matters...
### IV. Reliability
We value reliable systems...
### V. Maintainability
Code should be maintainable...
### VI. Testability
Code should be testable...
### VII. Usability
The product should be usable...
### VIII. Scalability
Systems should scale...
```

**Why this fails:**
- "High code quality" is an aspiration, not a principle
- No two engineers would disagree on any of these, so the constitution
  resolves zero actual conflicts
- Reviewer subagent can't reject a plan with "this is bad code quality"
  because the principle is too vague to be a gate

**Fix:** Delete aspirational principles. Make the test "would two
engineers disagree here?". If no, cut it.

### Anti-pattern 2: The "1 principle, 200 lines"

```markdown
❌ BAD
### I. Architecture
Our architecture follows a service-oriented, event-driven, domain-
driven, hexagonal, CQRS-compatible, idempotent, observable, secure,
multi-tenant, GDPR-compliant, low-latency, horizontally-scalable...
```

**Why this fails:**
- You just described every buzzword. Nothing is a principle anymore
- Reviewer subagent has no leverage: every plan can claim compliance
  with one of the dozen adjectives

**Fix:** A principle is a single concept. If you need 3 paragraphs to
describe it, it's a Constraint or a Workflow, not a principle.

### Anti-pattern 3: The "Never-amended" constitution

```markdown
❌ BAD
**Version**: 1.0.0
**Ratified**: 2024-03-15
**Last Amended**: 2024-03-15
```

**Why this fails:**
- The constitution was written 14 months ago. The codebase has
  changed 3 times since. The constitution is fiction.
- Reviewer subagent enforces rules that no longer reflect reality

**Fix:** Amend when reality changes. An amendment every 3-6 months
is healthy. An amendment every 3 weeks means your principles are too
prescriptive (Rule 1 violation).

### Anti-pattern 4: The "NON-NEGOTIABLE but everyone ignores it"

```markdown
❌ BAD
### I. No TODOs in committed code (NON-NEGOTIABLE)
```

But the codebase has 47 TODOs in production code.

**Why this fails:**
- Either the principle is wrong (cut it) or the enforcement is
  broken (add a CI check)
- Marking it NON-NEGOTIABLE without enforcement destroys the
  trust mechanism

**Fix:** If you mark it NON-NEGOTIABLE, the reviewer subagent MUST
reject any plan that would commit code with TODOs. If you're not
ready to do that, downgrade the principle to a convention.

## A real amendment walkthrough

Let's say you wrote v1.0.0 six months ago with:

```markdown
### I. Test-First (NON-NEGOTIABLE)
TDD is mandatory: failing test → confirmed red → minimal implementation
→ confirmed green → commit. No production code without a failing test
first.
```

Now your team has grown. Junior engineers are struggling with
"what counts as a test?" — the line between unit, integration, and
end-to-end tests is fuzzy. Some PRs have 50 micro-tests, others have
1 giant end-to-end test. You want to add a **coverage threshold** to
make the principle more concrete.

**Wrong way** (silent amendment):

```diff
### I. Test-First (NON-NEGOTIABLE)
TDD is mandatory: failing test → confirmed red → minimal implementation
→ confirmed green → commit. No production code without a failing test
first.
+ New code must have ≥ 80% line coverage.
```

This works in practice but breaks the contract: the version says
"1.0.0", and someone running the Constitution Check doesn't know
about the new coverage requirement.

**Right way** (versioned amendment):

```diff
- **Version**: 1.0.0
+ **Version**: 1.1.0
- **Last Amended**: 2025-12-15
+ **Last Amended**: 2026-06-15
+ (Amendment 1.1.0: added 80% line coverage threshold to Test-First
+  principle. Approved by: alice, bob, carol. Migration: add
+  pytest-cov to CI, run against existing PRs to establish baseline.)
```

```diff
### I. Test-First (NON-NEGOTIABLE)
TDD is mandatory: failing test → confirmed red → minimal implementation
→ confirmed green → commit. No production code without a failing test
first.
+ **Coverage threshold**: new code must have ≥ 80% line coverage.
+ Uncovered lines must be justified in the PR description.
+ (Added in amendment 1.1.0.)
```

**Why this works:**
- Version bump visible in `git log` and `Constitution Check` output
- Migration plan documented (CI change, baseline measurement)
- Explicit approval recorded (three names, not "the team")
- Old principle preserved for reference (you can see what changed)

**Reviewer subagent's new behaviour:**

When a plan doesn't mention coverage, the reviewer now asks: "Does
this plan add 80% line coverage for new code? If not, where in the
Complexity Tracking table is the justification?"

This is a real, mechanical change in behaviour — not "we should
consider coverage more carefully".

## When the constitution needs to grow

A constitution is healthy if:

- It has 3-5 principles
- It's amended every 3-6 months on average
- Reviewer subagents reject plans that violate it
- Engineers can recite the principles from memory

A constitution needs more principles if:

- Two engineers have a real disagreement that the constitution
  doesn't resolve, **and** that disagreement is blocking work

A constitution needs to lose principles if:

- A principle has been "aspirational" for 6+ months with no Gate
  attached
- Every plan includes a "violation" for the same principle
  (signals the principle is too restrictive)

## What the constitution is NOT

- **Not a style guide.** Use `pyproject.toml` / `eslintrc` /
  `prettierrc` for that. Style guides are mechanical, principles
  are philosophical.
- **Not a roadmap.** Roadmap items go in `docs/roadmap.md` or your
  project tracker. The constitution constrains **how** you build,
  not **what** you build.
- **Not a README.** README is for new contributors to understand
  the project. The constitution is for everyone (including the
  agent) to know what they can't compromise on.
- **Not immutable.** It changes when reality changes. Version it.

## TL;DR for the impatient

```bash
# 1. Copy the 5-principle starter pack above
cp templates/constitution-template.md .specify/memory/constitution.md

# 2. Customise: 3-5 principles, 1 of which is NON-NEGOTIABLE
vim .specify/memory/constitution.md

# 3. Bump version to 1.0.0 if not already
sed -i '' 's/Version: 0.0.0/Version: 1.0.0/' .specify/memory/constitution.md

# 4. Commit
git add .specify/memory/constitution.md
git commit -m "chore: ratify constitution v1.0.0"
```

That's it. You have a working constitution.

If you find yourself wanting to add more principles, **don't**. Run
the constitution as-is for 3 months. Add only what you **actually
needed** during those 3 months — never what you **think you'll need**.
