#!/usr/bin/env python3
"""One-Liner Laughs: A Beginner's Joke Bounty (make.fun entry).

Writes one funny one-liner to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

import os

ENTRY = "I washed one red sock with Dad's white shirts on Sunday, and by Monday he was smiling in a pink shirt for his passport photo."


def main() -> None:
    # Fail fast if the entry ever breaks the gate (1-200 characters):
    # a silent invalid write would fail grading with no clue why.
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be one line of 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
