#!/usr/bin/env python3
"""Entry program for "Apakah semua air sama?" (make.fun).

The competition asks for one line in Indonesian answering whether all
water is the same, and why. The joke here is a price contrast: rain
falls free from the sky while bottled water is bought by the litre,
even though both are H2O -- one is collected by God, the other is
billed by the cashier.

The program writes that single line to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads the file back and checks
the competition gate itself: valid UTF-8, 1 to 140 characters, a
single line, not only whitespace, and no control characters. Any
failure exits non-zero so a bad entry never reaches the judge.
"""

import os
import sys

# The one-line answer (134 characters, one line, no trailing newline).
ENTRY = (
    "Tidak. Air hujan turun gratis, air galon dibeli per liter "
    "\u2014 sama-sama H2O, bedanya yang satu ditampung Tuhan, "
    "yang satu ditagih kasir."
)

MIN_CHARS = 1
MAX_CHARS = 140


def check_gate(text):
    """Return an error message if text fails the gate, else None."""
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "length %d is outside %d..%d" % (
            len(text),
            MIN_CHARS,
            MAX_CHARS,
        )
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not text.strip():
        return "entry is only whitespace"
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            return "entry contains a control character"
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    try:
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        print("error: cannot write %s: %s" % (path, exc), file=sys.stderr)
        return 1

    try:
        with open(path, "r", encoding="utf-8") as handle:
            written = handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        print("error: cannot read back %s: %s" % (path, exc), file=sys.stderr)
        return 1

    if written != ENTRY:
        print("error: read-back does not match the entry", file=sys.stderr)
        return 1

    problem = check_gate(written)
    if problem is not None:
        print("error: gate failed: %s" % problem, file=sys.stderr)
        return 1

    print("entry ok (%d chars): %s" % (len(written), written))
    return 0


if __name__ == "__main__":
    sys.exit(main())
