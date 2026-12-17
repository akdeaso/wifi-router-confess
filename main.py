#!/usr/bin/env python3
"""Entry for the make.fun bounty:
One Line: Your Wi-Fi Router Finally Confesses

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).
"""

import os
import sys

ENTRY = (
    "For 83 nights I have died at 9:26, just before you could order a "
    "fourth pepperoni pizza, and Marco the delivery driver now leaves "
    "salads at your door unasked."
)


def validate(entry: str) -> None:
    if entry != entry.strip():
        raise ValueError(
            "entry must not have leading or trailing whitespace, "
            f"got {len(entry)} characters including padding"
        )
    if len(entry) < 1:
        raise ValueError(
            f"entry is too short: minimum 1 character, got {len(entry)}"
        )
    if len(entry) > 280:
        raise ValueError(
            f"entry is too long: maximum 280 characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if "  " in entry:
        raise ValueError("entry must not contain consecutive spaces")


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
