# FAQ — superpowers-spec-kit-hybrid v1.0.0

> **10 questions, 2 categories.** Each one was extracted from a real
> gap surfaced in the source docs (not invented). Click the "see also"
> links to read the long-form answer.
>
> Categories:
> - **Basics** (Q1-Q5): for first-time users
> - **Advanced** (Q6-Q10): for users who hit edges

---

## Basics

### Q1: How many principles should my constitution have?

**Short answer:** 3 to 5. Exactly 1 of them should be NON-NEGOTIABLE.

**Why that number?**

The test for "should this be a principle":

> *If two engineers would make different decisions about a feature
> and the constitution does NOT resolve the disagreement, this
> principle is missing.*

If you find yourself wanting to add a 6th principle, ask: "Has a
real decision been **blocked** by this absence?" If no, cut it.

**What if I already have 12 principles?**

Your constitution is one of the four anti-patterns. Most likely:

- 5 of them are aspirational ("aim for high quality") — cut them
- 3 of them are mechanical (style, tooling) — move them to
  `pyproject.toml` / `.eslintrc` / `prettierrc`
- 2 of them are duplicated — consolidate
- 2 of them are real principles — keep

You're left with 3-5 real principles. See
`constitution-deep-dive.md` § Anti-pattern 1.

**See also:** `constitution-deep-dive.md` Rule 1 (3-5 principles, not 20)

---

### Q2: What's the amendment flow? Can I just edit the constitution?

**Short answer:** No silent edits. Bump the version, document the
change, get explicit approval, plan the migration.

**Concrete steps:**

1. **Edit the constitution** to add/amend/remove a principle
2. **Bump the version** in the footer (`1.0.0` → `1.1.0`)
3. **Update `Last Amended`** to today's date
4. **Add a one-line note** describing the change, who approved it,
   and what the migration plan is:

   ```diff
   - **Version**: 1.0.0
   + **Version**: 1.1.0
   - **Last Amended**: 2026-03-15
   + **Last Amended**: 2026-07-15
   + (Amendment 1.1.0: added 80% coverage threshold to Test-First.
   +  Approved by: alice, bob, carol. Migration: add pytest-cov to CI.)
   ```

5. **Commit** with a message like `chore: amend constitution v1.0.0 → v1.1.0`
6. **Communicate** to anyone whose work it constrains

**Why this ceremony?**

A constitution is a contract. Silent edits break the contract:
reviewer subagents enforcing v1.0.0 don't know about your v1.1.0
change, and humans citing the version in code review don't know
either.

**See also:** `constitution-deep-dive.md` § Real amendment walkthrough

---

### Q3: I marked something NON-NEGOTIABLE but we keep granting exceptions. What now?

**Short answer:** You have three options, in order of preference.

**Option A: Amend the constitution.** If the exception is reasonable,
the principle is probably wrong. Bump the version, soften the
principle (e.g. downgrade from NON-NEGOTIABLE to a convention), or
narrow its scope.

**Option B: Enforce the principle.** If the principle is correct, you
need actual enforcement. That means: the reviewer subagent MUST
reject any plan that violates it. If you can't bring yourself to
write that into the skill, the principle is aspirational and should
not be NON-NEGOTIABLE.

**Option C: Delete the principle.** If neither A nor B works, the
principle is doing more harm than good. Delete it. A 4-principle
constitution that everyone respects beats a 6-principle constitution
that everyone ignores.

**The "easy" wrong option is to keep marking it NON-NEGOTIABLE while
routinely granting exceptions.** This destroys the trust mechanism:
engineers stop taking NON-NEGOTIABLE seriously, and reviewer
subagents start second-guessing whether you mean it.

**See also:** `constitution-deep-dive.md` Rule 3 + Anti-pattern 4

---

### Q4: My plan failed the Constitution Check. What do I do?

**Short answer:** Read the failure carefully — there are 3 cases.

**Case 1: NON-NEGOTIABLE principle violation.**

You violated a hard rule. Three sub-cases:

- **The principle is wrong** → amend the constitution first, then
  re-write the plan
- **You genuinely can't comply** → refactor the plan to comply
  (split the work, change the design, etc.)
- **It's a real edge case** → write a justification, get explicit
  approval from the principle owner, amend the constitution
  to handle the edge case (don't grant a one-time exception)

**Case 2: Convention/aspirational principle violation.**

Add a row to the plan's `Complexity Tracking` table:

```markdown
| Violation | Why needed | Simpler alternative rejected because |
|---|---|---|
| II. Library-First: shipping CLI tool without library wrapper | User needs shell deployable v1 | Wrapping adds 2 days for no v1 benefit; can refactor in v2 |
```

**Case 3: Stale Constitution Check (principle changed but plan
references old version).**

Re-read the constitution, re-run the check, update the plan's
Constitution Check table.

**See also:** `references/writing-plans.md` § Step 2 (Constitution Check)

---

### Q5: Can I skip TDD for "obvious" changes? My boss wants this demoed today.

**Short answer:** No. TDD is the one principle the hybrid does not
let you relax.

**Why not?**

- **"Obvious" changes are how subtle bugs get introduced.** The
  failing test would catch them in 10 seconds. The post-hoc test
  won't.
- **"The boss wants it today" is rationalisation.** Code without
  tests ships faster, breaks in production slower than you think,
  and fixes slower than you think. The math is bad.
- **The 2-5 minute TDD overhead is not where your demo slipped.**
  Find the real reason.

**What if it's literally a 1-line config change?**

TDD still applies, but the test is a smoke test (does the new config
load? does the existing test still pass?). 30 seconds of work.

**What if the test is impossible to write first?**

Stop and report back. Don't write production code to "explore".
Write the test against the spec, see it fail, then implement.

**See also:** `references/tdd.md` § "Iron Law" + § "Exceptions (ask Rich first)"

---

## Advanced

### Q6: I already have obra/superpowers installed. Can I install just the Spec Kit parts?

**Short answer:** Yes. The hybrid is designed so the new files are
additive. See `INSTALL.md` § Path B2 for the exact list.

**Files to copy:**

- `templates/constitution-template.md`
- `references/constitution-authoring.md`
- `references/plan-template-pitfalls.md`
- The "What was grafted" section of `SKILL.md` (paste it into your
  existing superpowers `SKILL.md`)
- The "12-category taxonomy" + "5-question cap" sections of
  `references/brainstorming.md`
- The "Constitution Check" sections of `references/writing-plans.md`

**Why you'd do this:**

- You already have a stable superpowers install
- You don't want to break anything
- You want the spec-quality tools without the multi-phase pipeline
  changes

**Why you might NOT want this:**

- You'll have two sources of truth (your modified SKILL.md + the
  hybrid)
- Future hybrid updates won't apply cleanly
- Better: install the hybrid fully, see if it works for you, revert
  if it doesn't

**See also:** `INSTALL.md` § Path B2

---

### Q7: I'm working in [some language other than Python]. Does the hybrid work?

**Short answer:** Yes — the hybrid is **language-agnostic**. The
shipped example is Python, but the workflow applies to anything.

**Why the example is Python:**

Python is a common "default" for examples, and `constitution-inspect`
needs no external dependencies (stdlib only). The hybrid itself is
all Markdown — no code generation or language detection.

**What to swap if you're not in Python:**

- Replace `constitution-inspect` with your own tool (or skip the
  example; the workflow doesn't require it)
- Replace the `pyproject.toml` install step in INSTALL.md with your
  language's package install (`npm install`, `cargo add`, etc.)
- Keep all the Markdown references as-is — they don't reference
  Python

**Will the worked example confuse my team?**

Maybe. If your team is allergic to Python, delete the
`examples/constitution-inspector/` directory from your install.
The skill works fine without it.

**See also:** matrix § "Use obra/superpowers alone if..." /
"Use spec-kit alone if..."

---

### Q8: I have 12 tasks in my plan. Did I do something wrong?

**Short answer:** Maybe. The rule is 2-5 minutes per task. 12 tasks
= 24-60 minutes of work. That's borderline; could be a single feature
or could be over-decomposed.

**How to tell:**

- Are the tasks independently testable? If yes, fine. If no, merge them.
- Does each task change ≥ 1 file with full TDD steps? If yes, fine.
  If a task is "update docs" with no test, it's ceremony, not a task.
- Can a fresh subagent (no context) do one task? If yes, fine. If
  the subagent needs tasks 1-7 to be done before task 8 makes sense,
  the tasks are too small.

**If over-decomposed:**

- Merge adjacent tasks that change the same files
- Cut "documentation update" tasks (fold them into the task that
  introduces the concept)
- Cut "review" tasks (review is the Phase 3 reviewer subagent, not
  a task)

**If under-decomposed (rare):**

- A single task that changes 5 files is usually 3-5 tasks

**See also:** `references/writing-plans.md` § "Task Granularity"

---

### Q9: Mid-execution, the subagent hits an ambiguity the plan doesn't resolve. What now?

**Short answer:** The subagent MUST stop and report. Don't let it
guess. Don't let it "figure it out". Stop.

**What the subagent should report:**

- What it was trying to do
- What the plan said
- What the actual situation is
- Why it can't proceed without input
- 2-3 possible interpretations + trade-offs (like a mini-brainstorm)

**What you (the human) do:**

- Pick an interpretation, OR amend the plan, OR add a task
- Re-dispatch the subagent with the updated plan

**What the plan should have done:**

This is a sign the plan was incomplete. The 12-category taxonomy
should have caught most ambiguities in Phase 1. Add a note to the
plan's `## Clarifications` (or `Deferred` list) for the next time.

**The wrong move:**

Letting the subagent improvise. The whole point of TDD + spec is
that the subagent has no need to improvise. If it's improvising,
the spec failed.

**See also:** `references/subagent-development.md` § "If you discover
an ambiguity that the plan doesn't resolve, STOP and report back"

---

### Q10: My constitution is v0.4.0. Should I bump to v1.0.0?

**Short answer:** Yes, when it's stable. v1.0.0 is the "ratified"
version, not a feature gate.

**When to bump to v1.0.0:**

- The principles have been in use for ≥ 1 month without anyone
  wanting to amend them
- At least one feature has been built against them (real-world
  validation)
- The 3-5 principles feel stable

**When NOT to:**

- "We just agreed on them in a meeting" — wait, run them for a
  month, see what breaks
- "We have 12 principles" — cut to 3-5 first, THEN bump to v1.0.0
- "We're going to add more later" — add when you have evidence,
  not when you have plans

**Why the version matters:**

`v0.x.x` says "this is experimental, expect changes". `v1.0.0`
says "this is a contract; we will only change it with explicit
amendment". Reviewer subagents and humans treating v0.x.x as a
hard contract is misuse.

**See also:** `constitution-deep-dive.md` § "Version it like code"

---

## Don't see your question?

1. Search the source docs:
   - `quickstart-tldr.md` (this folder, 1-page)
   - `superpowers-spec-kit-hybrid-README.md` (overview)
   - `constitution-deep-dive.md` (constitution specifics)
   - `tool-capability-matrix.md` (tool comparison)
2. The skill itself ships 9 in-depth references at
   `~/.hermes/skills/superpowers/references/`:
   - `brainstorming.md` (12-category scan, 5-question cap)
   - `writing-plans.md` (Constitution Check)
   - `subagent-development.md` (dispatch prompts)
   - `tdd.md` (Iron Law)
   - `systematic-debugging.md` (4-phase debugging)
   - `finishing-branch.md` (4 finishing options)
   - `constitution-authoring.md` (agent-facing reference)
   - `plan-template-pitfalls.md` (3 env-shaped gaps)
   - `examples/constitution-inspector.md` (worked example walkthrough)
3. The skill's `SKILL.md` is the main entry point and references
   all of the above.
