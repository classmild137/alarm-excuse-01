#!/usr/bin/env python3
"""alarm-excuse-01: one funny line, in the alarm clock's own voice.

The joke is built from the clock's own anatomy. Everyone blames the
alarm for a morning they snoozed away themselves, so the clock turns
the accusation around with the one gesture it can actually make: it
has two hands, and both of them point at the owner. The snooze count
does the concrete work up front, and the hands land the twist.
"""

import os
import sys

# The entry line. Gate: UTF-8 text, 1 to 200 characters, one line.
# Tightened on revision: the semicolon sets the scene in one breath,
# the capital ME carries the outrage, and the hands close it short.
LINE = (
    "I rang at seven; you hit snooze nine times and called ME "
    "unreliable \u2014 I have two hands, and both are pointing at you."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def check(line):
    """Refuse to ship anything the gate would refuse."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line has stray surrounding whitespace")
    if not line.strip():
        raise ValueError("line is only whitespace")
    line.encode("utf-8")  # raises if it cannot be encoded


def main(argv):
    check(LINE)
    out_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(payload)
    # Read it back: what landed on disk must be exactly the line.
    with open(out_path, "rb") as fh:
        landed = fh.read()
    if landed != payload:
        raise RuntimeError("output file does not match the entry line")
    print(LINE)
    print(f"wrote {len(payload)} bytes ({len(LINE)} chars) to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
