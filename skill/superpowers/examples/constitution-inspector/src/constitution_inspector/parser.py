import re
from dataclasses import dataclass, field

@dataclass
class Principle:
    roman: str
    name: str
    non_negotiable: bool
    description: str = ""

@dataclass
class Constitution:
    version: str = ""
    principles: list = field(default_factory=list)
    constraints: list = field(default_factory=list)
    governance_rules: list = field(default_factory=list)

_VERSION_RE = re.compile(r"\*\*Version\*\*:\s*(\S+)", re.MULTILINE)
_PRINCIPLE_HEADER_RE = re.compile(
    r"^###\s+(?P<roman>[IVX]+)\.\s+(?P<name>[^\n(]+)(?:\s*\((?P<tag>[^)]+)\))?",
    re.MULTILINE,
)

def parse_constitution(text: str) -> Constitution:
    c = Constitution()
    m = _VERSION_RE.search(text)
    if m:
        c.version = m.group(1)
    for pm in _PRINCIPLE_HEADER_RE.finditer(text):
        tag = (pm.group("tag") or "").strip().upper()
        c.principles.append(Principle(
            roman=pm.group("roman"),
            name=pm.group("name").strip(),
            non_negotiable=("NON-NEGOTIABLE" in tag),
        ))
    return c
