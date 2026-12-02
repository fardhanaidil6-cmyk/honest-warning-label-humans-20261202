#!/usr/bin/env python3
"""Entry program for make.fun bounty
u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.

Writes the entry -- one warning label for the box of a human being --
to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR when set,
else /output). The line is a fixed string, so every run writes exactly
the same file.

Craft (per the make.fun winner-analysis rules): two beats beat one
beat, specific concrete needs, a twist that lands, never end with a
shrug, deadpan understatement.
Beat 1: the human's maintenance requirements, stated like a device
spec -- eight hours of sleep, three meals, one compliment a day.
Beat 2: the failure mode -- without them it sighs, stalls, and blames
you. Painfully true, recognisable to anyone, quotable, one plain
sentence.
"""

import os

LINE = (
    "WARNING: Needs eight hours of sleep, three meals, and one "
    "compliment a day; without them it sighs, stalls, and blames you."
)


def write_entry(path):
    """Write the label to path as UTF-8, with no trailing newline."""
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read back and verify: a partial or failed write must fail loudly
    # instead of shipping a truncated entry.
    if os.path.getsize(path) != len(LINE.encode("utf-8")):
        raise SystemExit("entry.txt did not round-trip intact")
    with open(path, encoding="utf-8") as fh:
        if fh.read() != LINE:
            raise SystemExit("entry.txt did not round-trip intact")


def main():
    if not 1 <= len(LINE) <= 180:  # the gate: 1..180 chars
        raise SystemExit("entry outside the 1..180 char gate")
    if len(LINE.split()) > 25:  # the gate: at most 25 words
        raise SystemExit("entry over the 25-word gate")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    print("wrote", path, len(LINE), "chars",
          len(LINE.split()), "words",
          len(LINE.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
