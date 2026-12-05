#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun program/v1 entry.

Writes one committed Bitcoin price call to /output/entry.txt.

The call is a fixed, hand-written line: no network, no randomness, no
clock reads, so the output is byte-identical on every run. The line was
grounded in the live market on 5 December 2026: Bitcoin had just flushed
to $42,000 (lowest since February 2024), liquidating about $3.6B of
leveraged positions, before bouncing back above $45,000, after a
quantum-security scare from US agencies drove a 13% one-day drop.
"""

import os

ENTRY = (
    # One sentence, 136 characters: inside the 1-160 character gate.
    "Bitcoin reclaims $50,000 by Monday: the $42,000 capitulation wick "
    "flushed $3.6B of leverage, and the quantum scare is already priced in."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
