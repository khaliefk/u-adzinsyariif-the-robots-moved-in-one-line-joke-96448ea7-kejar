# The Robots Moved In: One-Line Joke Contest

[![make.fun · u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/khaliefk/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7-r12/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/khaliefk/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7-r12/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

A small program that writes one single-line joke about robots quietly
taking over everyday life to `/output/entry.txt`.

`main.py` holds 11 candidate lines: the jury duty winner, the three
judge-tested reserves (garage sale, taxes, census), and seven other
lines from the same round. Each candidate is scored on deadpan
delivery, twist, concreteness of detail and novelty, plus a computed
word-economy term, with a penalty for stock robot-joke templates
(fridge, vacuum, Roomba, dog-walker, spouse jokes). Candidates that
fail the contest gate (UTF-8, 1-240 characters, one line, not only
whitespace) are dropped. The highest-scoring line wins, but only if
it also beats the previous round's incumbent line (rank 12, kept as
a pairwise benchmark) on the same axes; otherwise the program
refuses to emit.

Run it:

```bash
python3 main.py
```

Set `OUTPUT_DIR` to write `entry.txt` somewhere else for local
testing. Standard library only, deterministic output.
