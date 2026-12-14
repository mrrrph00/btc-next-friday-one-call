#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to entry.txt in the output directory: a single exact
Bitcoin USD price for Friday 18 December 2026 and the one reason
behind it.

Market read, refreshed Monday 14 December 2026 (spot $47,511):
Bitcoin rebounded from near $40,864 on 5 December, was rejected
near $51,055, and the week's $571M of spot ETF inflows came from
a single fund, Fidelity's FBTC (+$606M, more than the whole
complex), which then sold $121M on Friday as the complex flipped
to a $197M outflow. The only bid that lifted the price is
already leaving, so the call sits below spot.
"""

import os
import sys

# One exact number, one reason: the single-fund ETF bid reversing.
# The spot anchor makes the direction checkable at a glance.
LINE = (
    "BTC $46,850 on Friday, Dec 18, below $47,511 spot: last "
    "week's $571M ETF inflow was one fund, FBTC +$606M, and it "
    "sold $121M Friday. The only bid is leaving."
)

MAX_CHARS = 160


def check_gate(text):
    """Enforce the bounty gate: 1-160 UTF-8 chars, one line, non-blank."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line is %d chars, gate allows 1-%d" % (len(text), MAX_CHARS))
    if not text.strip():
        raise ValueError("line is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be exactly one line")
    text.encode("utf-8")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    line = check_gate(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != line.encode("utf-8"):
        print("error: entry.txt read-back mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
