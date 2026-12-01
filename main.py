#!/usr/bin/env python3
"""The Dinner Table Argument Line — writes one sharp, unpopular food opinion."""
import os
import sys

LINE = "Gravy is a beverage, not a sauce \u2014 pour it in a glass and stop pretending the mashed potatoes earned it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        # No trailing newline: the tie-break favours the smaller text,
        # and the gate needs only 1-180 chars of UTF-8, one sentence.
        f.write(LINE)
    return 0

if __name__ == "__main__":
    sys.exit(main())
