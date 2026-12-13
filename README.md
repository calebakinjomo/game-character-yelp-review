# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/calebakinjomo/game-character-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/calebakinjomo/game-character-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
"Your Game Character's One-Line Yelp Review of How You Play".

## What it does

`main.py` writes one line to `/output/entry.txt` — a Yelp-style review by a
video game character rating the player who controls them. The review names one
concrete player habit (hoarding loot and never using it) and lands a joke
about it:

> ★☆☆☆☆ He hoards 999 arrows and uses his fists. On a dragon. I watched him punch a dragon for twenty minutes. The dragon filed a complaint.

The line is 138 characters, one line, English — inside the 199-character gate.
The program self-checks that gate on every run (it asserts the length and
that the entry contains no newline) before writing the file.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the exact same line.
