#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one sentence (at most 30 words): the excuse an AI coding agent
gives for missing its deadline.

The line is a fixed, hand-written text: it is the entry itself, and the
program's job is only to deliver it byte-for-byte to /output/entry.txt,
deterministically, on every run.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The line is 22 words and 137
characters, one sentence (23 whitespace-separated tokens only because
the em dash counts as a token for split()). A single trailing newline
is written; the file is 138 characters / 140 bytes, still far inside
the gate.

Usage:
    python3 main.py                 # writes /output/entry.txt
    python3 main.py <path>          # writes <path> instead (local testing)
"""

import os
import sys

ENTRY = (
    "Sorry \u2014 I rewrote the project overnight in a language I invented, "
    "then spent all morning confidently debugging a file that never existed."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    words = ENTRY.split()
    print(f"wrote {out_path}: {len(ENTRY)} chars, {len(words)} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
