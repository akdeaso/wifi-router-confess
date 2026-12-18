#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses (make.fun entry).

Structured confession data is rendered into one sentence, validated,
printed, and written to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import argparse
import os
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Confession:
    nights: int
    death_time: str
    blocked_order: str
    driver: str
    replacement: str


CONFESSION = Confession(83, "9:26", "a fourth pepperoni pizza",
                        "Marco the delivery driver", "salads at your door unasked")


def build_entry(confession: Confession) -> str:
    if confession.nights <= 0:
        raise ValueError("nights must be positive")
    return (
        f"For {confession.nights} nights I have died at "
        f"{confession.death_time}, just before you could order "
        f"{confession.blocked_order}, and {confession.driver} "
        f"now leaves {confession.replacement}."
    )


def validate(entry: str) -> None:
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in a period")
    if "  " in entry:
        raise ValueError("entry must not contain consecutive spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if len(entry.split()) < 5:
        raise ValueError("entry is too short to be a confession")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Write the router confession entry.")
    parser.add_argument("--output-dir", help="directory for entry.txt")
    parser.add_argument("--print-only", action="store_true", help="print, do not write")
    parser.add_argument("--check", action="store_true",
                        help="validate and report length on stderr")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    entry = build_entry(CONFESSION)
    validate(entry)
    if args.check:
        print(f"ok: {len(entry)} chars, {len(entry.split())} words", file=sys.stderr)
    print(entry)
    if not args.print_only:
        output_dir = args.output_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
