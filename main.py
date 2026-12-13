#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one line (138 characters) to /output/entry.txt: a Yelp-style review
by a video game character rating the player who controls them. The review
names one concrete player habit -- hoarding loot and never using it -- and
lands a joke about it.

Deterministic: the same line is written on every run.
"""

import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 He hoards 999 arrows and uses his fists. "
    "On a dragon. I watched him punch a dragon for twenty minutes. "
    "The dragon filed a complaint."
)


def validate_entry(text: str) -> None:
    """Enforce the competition gate: 1-199 chars, one line, not blank.

    Raises ValueError (not AssertionError) so the checks survive
    `python -O`, which strips plain asserts.
    """
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
        raise ValueError("entry must not contain control characters")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
