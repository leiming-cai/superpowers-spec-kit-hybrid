# Pull request

## What

One-sentence description of the change.

## Why

Link to the issue (if any) and explain the motivation.

## What changed

- [ ] (one bullet per logical change)
- [ ]

## Test plan

- [ ] `cd examples/constitution-inspector && python -m pip install -e . && python -m pytest tests/ -v` still shows 8/8 PASS
- [ ] `cd docs && grep -rn 'superpowers-spec-kit-hybrid-README\.md' .` — no broken cross-refs introduced
- [ ] (any other check specific to your change)

## Provenance

If this change grafts from obra, spec-kit, or another source, name it
here so it can be added to the provenance table in `CHANGELOG.md`.
