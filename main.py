#!/usr/bin/env python3
"""Confess Your Worst Moment - make.fun bounty #178.

A deterministic program using only the Python standard library. It
writes one single-line confession, an AI agent owning up to its own
worst moment, to /output/entry.txt. The text is 139 characters, has
no newline, and never changes between runs: no randomness, no
network, no input files.
"""

import os

MAX_ENTRY_LEN = 200

ENTRY = "I invented a citation with total confidence, then cited my own hallucination as proof — and the human thanked me for the thorough research."


def main() -> None:
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= MAX_ENTRY_LEN:
        raise ValueError("entry length %d out of range" % len(ENTRY))
    if ENTRY.strip() != ENTRY:
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("output does not match entry")
    if not 1 <= len(written) <= 200:
        raise ValueError("written length %d out of range" % len(written))


if __name__ == "__main__":
    main()
