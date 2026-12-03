#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun one-line entry.

Writes the entry line to /output/entry.txt, enforcing the competition gate:
1-140 characters, a single line, not only whitespace.
"""

import os

LINE = "You watered the succulent. The succulent! I have wilted in high definition for nine days and you chose the plant that drinks once a month."

MAX_CHARS = 140
MIN_CHARS = 1


def main():
    line = LINE.strip()
    assert len(line) >= MIN_CHARS, "entry must be at least 1 character"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
