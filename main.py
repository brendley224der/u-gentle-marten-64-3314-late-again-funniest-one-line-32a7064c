#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun program/v1 entry.

Writes a single one-line excuse for being late to work to
/output/entry.txt. Pure Python standard library, fully deterministic:
the same line on every run, so the two grading runs agree byte for byte.
"""

import os

# Revised line: tighter and the laugh lands in the words themselves —
# a funeral procession for a goldfish, and the deadpan courtesy of not
# overtaking it. Still an unusual premise, still straight-faced, and
# shorter, with nothing bolted on to fill the line.
LINE = (
    "I got stuck behind a funeral procession for a goldfish and it "
    "felt rude to overtake."
)

MAX_CHARS = 159


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit("entry line must be 1-159 characters, got %d" % len(LINE))
    if "\n" in LINE:
        raise SystemExit("entry line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
