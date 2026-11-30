#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes a single one-line complaint from a dog to /output/entry.txt.
Python 3 stdlib only, no network.
"""

import os

ENTRY = "You left the house without me and came back smelling like three other dogs — I counted."
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Pre-write validation: single line, 1-140 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read-back verify: UTF-8, single line, 1-140 chars, not blank.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    lines = content.rstrip("\n").split("\n")
    if len(lines) != 1:
        raise ValueError(f"expected 1 line in output, got {len(lines)}")
    validate(lines[0])
    print(f"Wrote {len(lines[0])} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
