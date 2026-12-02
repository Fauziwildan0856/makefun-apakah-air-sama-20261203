#!/usr/bin/env python3
"""Apakah semua air sama? -- one-line answer writer.

Writes a single witty Indonesian one-liner answering whether all water
is the same, and why, to $MAKEFUN_OUTPUT_DIR/entry.txt, then reads it
back and verifies the competition gate: UTF-8 text, 1-140 characters,
one line, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Tidak. Air hujan turun gratis, air galon dibeli per liter "
    "\u2014 sama-sama H2O, bedanya yang satu ditampung Tuhan, "
    "yang satu ditagih kasir."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    if text != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 140):
        print(f"gate failed: length {len(text)} not in 1..140", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in text):
        print("gate failed: entry contains a control character", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1
    print(f"entry ok ({len(text)} chars): {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
