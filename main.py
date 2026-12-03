#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes one line - the funniest excuse for arriving late to a meeting -
to /output/entry.txt (and prints it).
"""

import os
import sys

LINE = "Sorry I'm late \u2014 the office face scanner didn't recognise me before coffee, so security flagged me as an intruder and I had to re-interview for my own job."

def main() -> int:
    text = LINE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
    # not only white space, a single line. Fail loudly instead of
    # shipping a bad entry.
    if not text:
        print("entry line is empty", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(f"entry line fails the gate: {len(text)} chars", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    if not text.endswith("."):
        print("entry line must be one sentence ending in a period", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: the grader reads these exact bytes.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != text:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    print(text)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
