import argparse
import sys
from pathlib import Path

from .parser import parse_constitution
from .renderer import render

EXIT_OK = 0
EXIT_NOT_FOUND = 2
EXIT_PARSE_ERROR = 3


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        prog="constitution-inspect",
        description="Inspect a superpowers project's constitution",
    )
    p.add_argument(
        "--path",
        default=".specify/memory/constitution.md",
        help="Path to constitution.md",
    )
    p.add_argument(
        "--format", choices=["human", "json"], default="human"
    )
    args = p.parse_args(argv)

    path = Path(args.path)
    if not path.exists():
        print(
            f"Constitution not found at `{path}`. Run `superpowers init` first.",
            file=sys.stderr,
        )
        return EXIT_NOT_FOUND
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        print(
            f"Constitution file is empty: `{path}`.",
            file=sys.stderr,
        )
        return EXIT_PARSE_ERROR
    try:
        constitution = parse_constitution(text)
    except Exception as e:  # noqa: BLE001
        print(
            f"Failed to parse constitution `{path}`: {e}",
            file=sys.stderr,
        )
        return EXIT_PARSE_ERROR
    print(render(constitution, fmt=args.format))
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
