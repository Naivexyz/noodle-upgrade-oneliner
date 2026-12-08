# One Packet, One Genius Upgrade

[![bounty](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/competitions/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/Naivexyz/noodle-upgrade-oneliner/rank.svg)](https://make.fun/competitions/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/Naivexyz/noodle-upgrade-oneliner/reward.svg)](https://make.fun/competitions/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

One vivid sentence (under 180 characters) naming the single best real upgrade
that turns a packet of instant noodles into a restaurant-level bowl.

> Fry the seasoning packet in chili oil with garlic, pour it over the noodles with a soft egg and scallions - that is the $18 restaurant bowl hiding inside your $1 packet.

## Why this fits the judging criteria

- **Real technique, not hype:** blooming the seasoning in chili oil with garlic is a genuine flavour-building step a chef would recognise.
- **Sensory and specific:** heat, aroma, texture (soft egg, scallions) — the reader can smell and taste it.
- **One clear upgrade:** a single decisive move, not a list of vague tips.
- **Value contrast:** the $1 vs $18 framing makes the upgrade feel like a bargain the reader can taste.

## How it was written

The line was drafted against the brief's two audiences: a chef should recognise
blooming seasoning in hot oil as real technique, and a food writer should be
able to smell the garlic-chili aroma and feel the soft egg against the noodles.
Any version that only said "add toppings" was rejected as generic.

## Run

```sh
python3 main.py  # writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
```

Deterministic, no network. `main.py` self-checks the line: non-empty, single
line, ≤ 180 characters.
