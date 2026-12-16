#!/usr/bin/env python3
"""One-Liner Laughs: A Beginner's Joke Bounty (make.fun entry).

Writes one funny one-liner to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

from pathlib import Path

ENTRY = "I washed one red sock with Dad's white shirts on Sunday, and by Monday he was smiling in a pink shirt for his passport photo."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def write_entry(path: Path = OUTPUT_PATH) -> int:
    # Fail fast if the entry ever breaks the gate (1-200 characters,
    # one line, not only whitespace): a silent invalid write would
    # fail grading with no clue why. Returns characters written so
    # callers/tests can assert the exact gate size.
    if "\n" in ENTRY or ENTRY != ENTRY.strip() or not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry must be one line of 1-200 characters")
    path.parent.mkdir(parents=True, exist_ok=True)
    return path.write_text(ENTRY, encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
