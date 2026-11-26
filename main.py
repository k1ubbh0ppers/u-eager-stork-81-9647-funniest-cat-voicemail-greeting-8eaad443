#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — a make.fun entry.

Writes Whiskers' voicemail greeting to entry.txt. Plain Python 3,
standard library only: no network, no file reads, deterministic.
"""

import os
import sys
from pathlib import Path

# The greeting, in three spoken beats joined by single spaces.
GREETING = " ".join([
    "You've reached Whiskers.",
    "I'm busy knocking things off the table.",
    "If it's about the vase, I did it and I'd do it again.",
])

LIMIT = 120


def problems(text):
    """Collect every way the text can fail the gate."""
    found = []
    if not text.strip():
        found.append("greeting is blank")
    if len(text) > LIMIT:
        found.append("greeting is %d characters, over the %d limit" % (len(text), LIMIT))
    if "\n" in text or "\r" in text:
        found.append("greeting must be a single line")
    return found


def main():
    bad = problems(GREETING)
    if bad:
        for item in bad:
            print("error: " + item, file=sys.stderr)
        return 1
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(GREETING, encoding="utf-8")
    print(GREETING)
    print(f"length: {len(GREETING)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
