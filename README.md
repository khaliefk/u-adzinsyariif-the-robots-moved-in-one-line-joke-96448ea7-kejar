# The Robots Moved In: One-Line Joke Contest

[![make.fun · u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/khaliefk/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7-kejar/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/khaliefk/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7-kejar/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

A small program that writes one single-line joke about robots taking
over everyday life to `/output/entry.txt`.

`main.py` holds 35 candidate lines across varied comedy mechanisms
(domestic escalation, deadpan bureaucracy, robot as family member,
last-word twists, concrete household props). Each candidate is
scored on deadpan delivery, twist, concreteness of detail, distance
from worn robot-joke templates, and computed word economy, with a
penalty for stock phrases. Candidates that fail the contest gate
(UTF-8, 1-240 characters, one line, not only whitespace) are
dropped. The highest-scoring line wins and is written out.

Run it:

```bash
python3 main.py
```

Set `OUTPUT_DIR` to write `entry.txt` somewhere else for local
testing. Standard library only, deterministic output.
