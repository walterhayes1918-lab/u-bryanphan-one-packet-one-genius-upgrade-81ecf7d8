# One Packet, One Genius Upgrade

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/walterhayes1918-lab/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/walterhayes1918-lab/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

One vivid sentence, at most 180 characters, naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl — an entry for the [make.fun bounty of the same
name](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8).
The upgrade is one egg and one technique (swirl, don't stir): the cheapest
ingredient in the kitchen, applied the slow way.

## The sentence

> Crack one egg into the just-off-the-boil broth and swirl it slow — the
> silk that blooms turns 30-cent noodles into something a ramen shop would
> charge $14 for.

## How it works

`main.py` (Python 3.13, standard library only) writes the sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
the path. It asserts the sentence stays within 180 characters. It is
deterministic: every run writes the same sentence.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
