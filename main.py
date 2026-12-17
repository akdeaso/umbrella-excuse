#!/usr/bin/env python3
"""Entry for the make.fun bounty:
The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).
"""

import os
import sys

ENTRY = (
    "You left me dripping, hooked on the library radiator for all 212 pages "
    "of your overdue novel, so Mrs. Okafor claimed me, renewed me twice, "
    "and stamped me due back never."
)


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
