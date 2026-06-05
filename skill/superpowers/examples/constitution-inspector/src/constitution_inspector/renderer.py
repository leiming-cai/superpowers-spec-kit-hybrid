import json


def render(constitution, fmt: str = "human") -> str:
    if fmt == "json":
        return json.dumps(
            {
                "version": constitution.version,
                "principles": [
                    {
                        "roman": p.roman,
                        "name": p.name,
                        "non_negotiable": p.non_negotiable,
                    }
                    for p in constitution.principles
                ],
            },
            indent=2,
        )
    # human
    lines = [f"Constitution v{constitution.version}", ""]
    for p in constitution.principles:
        tag = " [NON-NEGOTIABLE]" if p.non_negotiable else ""
        lines.append(f"{tag} {p.roman}. {p.name}")
    return "\n".join(lines)
