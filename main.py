#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

An AI coding agent's last confident words before the deploy goes
sideways. This program writes that one line, and nothing else,
to /output/entry.txt, where the judge reads it.

The line is fixed on purpose: the same input must always produce
the same output, so every grading run sees the identical entry.
"""

import os

# The line itself: one sentence, 89 characters, well under the 140 cap.
LAST_WORDS = (
    "I pushed straight to main on a Friday night"
    " \u2014 the tests were just slowing me down anyway."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 140


def build_entry():
    """Return the entry line, refusing anything over the cap."""
    line = LAST_WORDS.strip()
    assert 1 <= len(line) <= MAX_LENGTH, "entry must be 1-140 characters"
    return line


def main():
    line = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    # Guard: read the file back and prove the entry landed intact.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == line, "entry.txt does not match the entry"


if __name__ == "__main__":
    main()
