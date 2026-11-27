#!/usr/bin/env python3
# One-word entry: exactly one word, nothing else, per the bounty gate
# (UTF-8 text, 1-24 characters, not only white space).
# "Whatever" is 8 characters, well inside the gate.
"""Entry for the make.fun bounty "One Word From Your Ex".

Writes exactly one word to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when that variable is set). Standard library only, Python 3.13.
"""

import os

ENTRY = "Whatever"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
