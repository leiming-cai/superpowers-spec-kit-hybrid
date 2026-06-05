# Contributing

Thanks for your interest in the hybrid skill! Since this is a
Markdown-only repo (no application code to compile), the contribution
loop is short and friendly.

## What you can help with

- **Bug reports** — something in the worked example broke, or a
  reference contradicts the example
- **Documentation fixes** — typo, broken link, unclear wording
- **New worked examples** — for non-Python languages (Node, Rust, Go,
  etc.) the pipeline is language-agnostic and we have only one example
  so far
- **Constitution amendment proposals** — open an issue first to
  discuss; see the governance flow in
  `docs/constitution-deep-dive.md`

## How to contribute

1. **Open an issue first** for non-trivial changes. Discuss the
   motivation, the proposed change, and the migration plan (if any).
2. **Fork the repo** and make your change in a topic branch.
3. **Run the worked example** to make sure you didn't break anything:
   ```bash
   cd examples/constitution-inspector
   python3 -m pip install -e .
   python3 -m pytest tests/ -v   # expect: 8 passed
   ```
4. **Open a pull request** with:
   - A short title describing the change
   - A "Why" section linking to the issue (if any)
   - A "What changed" section
   - A "Test plan" section confirming the 8/8 example tests still pass
5. **Wait for review**. The maintainer will either merge, request
   changes, or close with a rationale.

## Style guide

- **Markdown is the language.** No code-generation step, no build
  step, no formatter config.
- **Match existing tone.** This repo is opinionated but friendly. See
  `docs/INDEX.md` for the existing voice.
- **One PR = one concern.** Don't bundle a typo fix with a new
  reference file.
- **Cite sources.** If you're grafting something from obra, spec-kit,
  or another source, say so in the PR description (and update
  `CHANGELOG.md` accordingly).

## What we won't merge

- Anything that breaks the 8/8 worked-example test
- Changes to the LICENSE (this is a derivative work of MIT-licensed
  sources; license is fixed)
- Removal of provenance/citation in `CHANGELOG.md`
- Substantive new features without an open issue / discussion first

## Code of conduct

Be kind. Assume good faith. We're all trying to ship better software.
