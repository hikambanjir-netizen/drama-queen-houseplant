#!/usr/bin/env python3
"""Drama Queen Houseplant -- make.fun bounty entry (program/v1).

Writes one dramatic line, spoken by a houseplant nobody has
watered, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure standard library, deterministic, no network, no environment
reads except MAKEFUN_OUTPUT_DIR.
"""

import os

LINE = "I watched you carry a $7 latte past me every morning for a month. A latte. I asked for tap water."


def check_gate(line):
    """Mirror the bounty gate: 1-140 chars, single line, not blank."""
    if not line or line != line.strip():
        raise SystemExit("gate: entry is empty or has surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate: entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise SystemExit("gate: entry is %d chars, must be 1-140" % len(line))


def main():
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
