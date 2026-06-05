# [PROJECT_NAME] Constitution

<!-- Borrowed structure from GitHub Spec Kit (github/spec-kit, MIT).
     Adapted for superpowers — used as a hard gate before Phase 2 of writing-plans.
     The constitution is project-scoped: one per repo, not per feature. -->

## Core Principles

### I. [PRINCIPLE_NAME]
[One-paragraph description of the principle and the behaviour it mandates.]

Example: "**Test-First (NON-NEGOTIABLE)** — TDD mandatory: failing test written → user-approved
→ test runs red → then implement. Red-Green-Refactor cycle strictly enforced.
No production code without a failing test first."

### II. [PRINCIPLE_NAME]
[Description.]

### III. [PRINCIPLE_NAME]
[Description.]

### IV. [PRINCIPLE_NAME]
[Description.]

### V. [PRINCIPLE_NAME]
[Description.]

<!-- Spec Kit default principles you can pull from as-is:
     - I.  Library-First
     - II. CLI Interface (text in/out protocol: stdin/args → stdout, errors → stderr)
     - III. Test-First (NON-NEGOTIABLE)
     - IV. Integration Testing (focus areas: new library contracts, contract changes,
                                   inter-service communication, shared schemas)
     - V.  Observability + Simplicity (YAGNI)
-->

## [SECTION_2_NAME: Additional Constraints]

<!-- Examples: technology stack, security requirements, performance standards,
     deployment policies, compliance needs. -->

[SECTION_2_CONTENT]

## [SECTION_3_NAME: Development Workflow]

<!-- Examples: code review requirements, testing gates, deployment approval,
     branch naming, commit conventions, PR template. -->

[SECTION_3_CONTENT]

## Governance

<!-- Constitution supersedes all other practices. Amendments require:
     (1) documented change, (2) explicit approval, (3) migration plan if behaviour changes. -->

[GOVERNANCE_RULES]

---

**Version**: [CONSTITUTION_VERSION, e.g. 1.0.0]
**Ratified**: [YYYY-MM-DD]
**Last Amended**: [YYYY-MM-DD]

<!-- Where this file lives: <repo-root>/.specify/memory/constitution.md
     The path is the one Spec Kit uses; superpowers reads it from there so both
     tools (if both are installed) see the same source of truth. -->
