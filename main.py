#!/usr/bin/env python3
"""The Worst Line an AI Could Say — entrypoint.

Writes one pickup line, the worst an AI could plausibly deliver, to
/output/entry.txt (or $ENTRY_OUTPUT). Deterministic: same bytes every run.
"""

import os
import sys

# Setup: the machine's claim — it has read everything the reader typed.
SETUP = "Based on everything you have ever typed, your next word is"
# Punch: the twist lands on the last word.
PUNCH = "yes"

LINE = SETUP + " " + PUNCH


def validate(line):
    """Guard: the gate wants UTF-8 text of 1 to 140 characters."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty and not only whitespace")
    if len(line) > 140:
        raise ValueError("line is %d characters, over the 140 limit" % len(line))
    line.encode("utf-8")
    return line


def write_entry(path):
    """Write the line deterministically, with no trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return LINE


def main():
    validate(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    line = write_entry(out)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
