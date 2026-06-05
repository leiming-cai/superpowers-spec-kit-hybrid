from constitution_inspector.parser import parse_constitution

def test_parser_extracts_version_from_footer():
    md = """# Project Constitution

## Core Principles

### I. Test-First
TDD is mandatory.

---

**Version**: 1.2.3 | **Ratified**: 2026-01-01
"""
    c = parse_constitution(md)
    assert c.version == "1.2.3"

def test_parser_extracts_principles_with_titles():
    md = """## Core Principles

### I. Test-First (NON-NEGOTIABLE)
TDD is mandatory.

### II. CLI Interface
Every library exposes CLI.
"""
    c = parse_constitution(md)
    assert len(c.principles) == 2
    assert c.principles[0].name == "Test-First"
    assert c.principles[0].non_negotiable is True
    assert c.principles[1].name == "CLI Interface"
    assert c.principles[1].non_negotiable is False
