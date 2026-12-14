#!/usr/bin/env python3
"""Taste of Home one-liner, orthogonal challenger version.

Writes exactly one home-cooking line to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).

The pick moves to a new premise cluster: Dad's midnight snack
instead of the earlier stew or cabbage directions. The trick is
countable and doable tonight (butter the outside twice, press
flat with the kettle), the sensory cues lead (crackling crust,
cheese frying into lace), and the humour grows out of the
cooking itself rather than sitting on top of it. One named
dish, one trick anyone with a kettle can copy tonight.
"""

import os
import sys

ENTRY = (
    "Dad's midnight grilled cheese: butter the outside twice, fry "
    "until the crust crackles, then press it flat with the kettle "
    "so the cheese escapes and fries into lace."
)

MIN_BYTES = 60
MAX_BYTES = 199


def validate(line):
    """Check the line fits the bounty: one line, right length."""
    assert "\n" not in line and "\r" not in line
    assert line == line.strip()
    size = len(line.encode("utf-8"))
    assert MIN_BYTES <= size <= MAX_BYTES, size
    assert ":" in line, "needs a named dish and a trick"
    assert "butter" in line, "the trick must be a doable action"
    assert line.endswith("."), line[-2:]
    return line


def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
