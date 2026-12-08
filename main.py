#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes exactly one line that a CAPTCHA challenge says to the human trying
to prove they are not a robot, to /output/entry.txt.

The line is the machine's own voice: suspicious of the human, faintly
smug about its little bit of power, and politely demanding proof.
"""

import os

LINE = "You clicked 'I'm not a robot' so fast that only a robot would believe you. Please select all the crosswalks to make it up to me."

# The gate allows 1 to 200 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 200


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    if LINE.strip() != LINE or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line with no surrounding whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects outputs as another user: keep the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
