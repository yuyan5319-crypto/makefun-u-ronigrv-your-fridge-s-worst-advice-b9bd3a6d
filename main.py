#!/usr/bin/env python3
"""Your Fridge's Worst Advice.

Writes one line of terrible advice from a smart fridge to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
Standard library only.
"""

import os

LINE = (
    "Your leftovers expired Tuesday, but I turned my light off so you "
    "cannot see them \u2014 out of sight, out of food poisoning."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
