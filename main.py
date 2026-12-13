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


def main() -> None:
    # Self-check the competition gate: one line, 1-199 characters, English.
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
