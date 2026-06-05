# Brainstorming Reference

Source: obra/superpowers brainstorming skill, with Spec Kit's 12-category
ambiguity taxonomy and 5-question cap grafted in.

## Checklist (in order)

1. **Explore project context** — check files, docs, recent commits
2. **Check for project constitution** — read `.specify/memory/constitution.md`
   if it exists. If not, note that it will be created in step 5.
3. **Run ambiguity scan** — load the **12-category taxonomy** (below) and mark
   each category as Clear / Partial / Missing against the user's request.
4. **Ask clarifying questions** — one at a time, multiple choice preferred,
   **capped at 5 high-impact questions per session** (Spec Kit rule). If more
   than 5 categories are Partial/Missing, prioritise by Impact × Uncertainty.
5. **Propose 2–3 approaches** — with trade-offs and recommendation
6. **Present design** — in sections scaled to complexity, get approval after each
7. **Write design doc** — `docs/plans/YYYY-MM-DD-<topic>-design.md` → commit
8. **Hand off** to **Phase 2: Writing Plans** (which now runs the Constitution Check gate)

**HARD GATE:** Do NOT write any code until user approves design.

## Rules

- **One question per message only** (superpowers rule, preserved)
- **Multiple choice preferred over open-ended** (superpowers rule, preserved)
- **Maximum 5 clarifying questions per brainstorm session** (grafted from Spec Kit)
- **Use the 12-category taxonomy to drive question selection** (grafted from Spec Kit)
- Every project goes through this process — no exceptions for "simple" ones
- HARD GATE: Do NOT write code, scaffold, or implement anything until design is approved
- Propose 2–3 approaches before settling, lead with recommendation

## The 12-Category Ambiguity Taxonomy

> **Grafted from Spec Kit's `clarify.md` (lines 73–125).** Before asking the
> user anything, run a silent scan: for each category, mark Clear / Partial /
> Missing against the user's stated request. This ensures you don't ask
> redundant questions and don't miss critical domains.

| # | Category | What to check |
|---|----------|---------------|
| 1 | **Functional Scope & Behavior** | Core user goals, explicit out-of-scope declarations, user roles/personas |
| 2 | **Domain & Data Model** | Entities, attributes, relationships, identity rules, lifecycle/state transitions, data volume assumptions |
| 3 | **Interaction & UX Flow** | Critical user journeys, error/empty/loading states, accessibility or localization notes |
| 4 | **Non-Functional Quality Attributes** | Performance (latency, throughput), scalability limits, reliability/availability, observability |
| 5 | **Security & Privacy** | AuthN/Z, data protection, threat assumptions |
| 6 | **Compliance / Regulatory** | Any legal/regulatory constraints (GDPR, HIPAA, SOC2, etc.) |
| 7 | **Integration & External Dependencies** | External services/APIs and failure modes, data import/export formats, protocol/versioning |
| 8 | **Edge Cases & Failure Handling** | Negative scenarios, rate limiting, conflict resolution (e.g. concurrent edits) |
| 9 | **Constraints & Tradeoffs** | Technical constraints (language, storage, hosting), explicit tradeoffs or rejected alternatives |
| 10 | **Terminology & Consistency** | Canonical glossary terms, avoided synonyms |
| 11 | **Completion Signals** | Acceptance criteria testability, Definition of Done indicators |
| 12 | **Misc / Placeholders** | TODO markers, ambiguous adjectives ("robust", "intuitive") lacking quantification |

For each category with **Partial** or **Missing** status, you may add a
candidate question to your internal priority queue — but you will only ask
the user the **top 5 by Impact × Uncertainty**.

## How to pick the 5 questions (prioritisation)

1. **Scope > Security/Privacy > UX > Technical details** (Spec Kit ordering)
2. Skip questions whose answer doesn't materially change architecture, data
   modeling, task decomposition, test design, UX, or compliance validation
3. Skip questions the user already answered in earlier messages
4. Skip plan-level execution details (those go in Phase 2)
5. Combine related sub-questions into one multi-choice question when possible

**If you have more than 5 Partial/Missing categories:** ask the top 5, then
record the rest as **Deferred** in the design doc's `## Clarifications`
section with a one-line rationale ("better suited for Phase 2 plan
decomposition", "low impact on architecture", etc.).

## How to format each question (grafted from Spec Kit's clarify)

For multiple-choice questions:

```markdown
## Question [N]: [Topic]

**Context**: [Quote the relevant part of the user's request or current understanding]

**What we need to know**: [Specific question]

**Recommended:** Option [X] — <one-sentence reasoning>

| Option | Answer | Implications |
|--------|--------|--------------|
| A | [First option] | [What this means for the design] |
| B | [Second option] | [What this means for the design] |
| C | [Third option] | [What this means for the design] |
| Custom | Provide your own | [How to provide a custom answer] |

**Your choice**: _[wait for response]_
```

For short-answer (no meaningful discrete options):

```markdown
## Question [N]: [Topic]

**Context**: [Quote]

**Suggested:** <your proposed answer> — <brief reasoning>

Format: Short answer (<=5 words). You can accept by saying "yes" or
"suggested", or provide your own.
```

After each accepted answer, **immediately** add a bullet to the design doc's
`## Clarifications` section (see "Recording clarifications" below).

If the user says "yes" / "recommended" / "suggested", use your previously
stated recommendation as the answer.

## Recording clarifications (the Spec Kit increment-update pattern)

The design doc must include a `## Clarifications` section, **appended at the
end of Step 7**, that grows as the brainstorm progresses:

```markdown
## Clarifications

### Session YYYY-MM-DD

- Q1 (Functional Scope): "Should admin users be able to bulk-import via CSV?"
  → A: Yes, required for MVP.
- Q2 (Security & Privacy): "Auth method for v1?"
  → A: Email/password + OAuth2 (Google) only.
- Q3 (Non-Functional): "P95 latency budget for the search endpoint?"
  → A: < 500ms at 100 concurrent users.
- Q4 (Data Model): "Soft delete or hard delete for user accounts?"
  → A: Soft delete (recoverable for 30 days).
- Q5 (Edge Cases): "What happens when external payment API times out?"
  → A: Retry 3x with exponential backoff, then surface "try again" to user.

**Deferred to Phase 2 (plan)**: Q6 (Constraints): target deployment platform
(plan will determine); Q7 (Compliance): no GDPR requirements for v1 (user confirmed).
```

This section is **the single source of truth** for what was decided during
brainstorming. Phase 2 (Writing Plans) reads it first, alongside the constitution.

## Questions to Ask (high-signal starters, original superpowers list)

> These remain useful openers. Combine with the taxonomy to prioritise.

- What are you really trying to do? (purpose)
- What constraints exist? (time, tech stack, dependencies)
- What does success look like? (success criteria)
- What should this NOT do? (scope boundaries)
- What's the worst-case failure mode? (helps surface category 8)

## Design Sections to Cover

- Architecture overview
- Components and their responsibilities
- Data flow
- Error handling approach
- Testing strategy
- **Constitution alignment** (new) — note which constitution principles
  this design will need to satisfy; flag any apparent violations for
  the user to either redesign or formally violate

## After Design Approval

1. Write design to `docs/plans/YYYY-MM-DD-<topic>-design.md`
2. **Ensure the `## Clarifications` section is complete** (all 5 questions
   answered, deferred items listed)
3. Commit the design doc
4. **If the project has no constitution yet, the design doc must include
   a "Project Constitution" subsection** with the proposed principles
   (5 max, drawn from `templates/constitution-template.md`). The user
   approves the constitution as part of the design approval.
5. Hand off to writing-plans — no other skill, no implementation

## Relationship to Spec Kit (what we grafted, what we kept)

| Spec Kit behaviour | superpowers treatment |
|---|---|
| `__SPECKIT_COMMAND_CLARIFY__` (standalone command) | **Folded into brainstorming** as Steps 3-4 (taxonomy scan + 5-question cap) |
| `__SPECKIT_COMMAND_SPECIFY__` (standalone command) | **Replaced by design doc** (superpowers' design doc is richer: covers architecture, error handling, testing strategy — not just functional requirements) |
| 12-category taxonomy | **Adopted in full** as a brainstorming tool |
| 5-question cap | **Adopted** (was open-ended before) |
| `## Clarifications` incremental section | **Adopted** as part of design doc template |
| Constitution creation | **Adopted**, triggered when missing during brainstorm |
| Multi-choice question format | **Adopted** (was already superpowers' preference) |
| Open-ended 1-on-1 dialogue | **Preserved** — taxonomy drives prioritisation, not replacement |
