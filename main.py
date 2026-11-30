#!/usr/bin/env python3
"""Your Fridge's Worst Advice.

Writes one line of terrible advice from a smart fridge to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
Standard library only.

Usage:
    python3 main.py            write the line to entry.txt
    python3 main.py --check    print the line and its character count
                               without writing anything
"""

import os
import sys

LINE = (
    "Your leftovers expired Tuesday, but I turned my light off so you "
    "cannot see them \u2014 out of sight, out of food poisoning."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate_line(line: str) -> None:
    """Enforce the competition's entry gate at runtime.

    The entry must be a single non-empty line of 1-280 characters.
    Raises ValueError with a clear message when the gate is violated.
    """
    if not line.strip():
        raise ValueError("entry line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line (no line breaks)")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters; "
            f"must be {MIN_CHARS}-{MAX_CHARS} characters"
        )


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv

    try:
        validate_line(LINE)
    except ValueError as exc:
        print(f"error: invalid entry line: {exc}", file=sys.stderr)
        return 1

    if "--check" in args:
        print(LINE)
        print(f"characters: {len(LINE)}")
        return 0

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
