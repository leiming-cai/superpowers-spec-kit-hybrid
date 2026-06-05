from constitution_inspector.parser import parse_constitution
from constitution_inspector.renderer import render

def test_renderer_human_format():
    md = """## Core Principles

### I. Test-First (NON-NEGOTIABLE)
TDD.

---
**Version**: 0.1.0
"""
    c = parse_constitution(md)
    out = render(c, fmt="human")
    assert "Constitution v0.1.0" in out
    assert "[NON-NEGOTIABLE] I. Test-First" in out

def test_renderer_json_format():
    md = """## Core Principles

### I. CLI
Stdout.
---
**Version**: 2.0.0
"""
    c = parse_constitution(md)
    import json
    data = json.loads(render(c, fmt="json"))
    assert data["version"] == "2.0.0"
    assert data["principles"][0]["name"] == "CLI"
