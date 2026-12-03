# One-Star Earth: An Alien's Verdict

[![make.fun](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/irogayoh-png/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/irogayoh-png/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

An entry for the [One-Star Earth: An Alien's Verdict](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1) bounty on make.fun.

## What it does

`main.py` writes one two-sentence review of Earth, filed by a disappointed alien tourist, to `/output/entry.txt` (125 characters, no trailing newline):

> They drive on different sides of the road depending on the country, and nobody thought to mention it at the border. One star.

The review treats a human custom as strange transport: the driving side changes by country and nobody warns the visitor at the border. One specific grievance, deadpan, closing on the verdict a real review site would publish.

## How it was chosen

Sixteen candidates were written and played against each other two ways round in an arena judged on the competition's own criteria — alien Earth review first, then fresh-eyes complaint, one specific grievance, deadpan humour, and a closing verdict. The winner went 5–0 in the shortlist round-robin and beat the known gold-set lines head-to-head in both orders (see `ARENA.md`).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` is deterministic: it always writes the same text, using only the Python standard library, with no network access and no model call.
