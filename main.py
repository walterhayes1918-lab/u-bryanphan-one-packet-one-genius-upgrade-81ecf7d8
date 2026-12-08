"""One Packet, One Genius Upgrade.

Writes one vivid sentence, no longer than 180 characters, naming the
single best real-world upgrade that turns a packet of instant noodles
into a restaurant-grade bowl, for the make.fun bounty of the same name.
A chef recognises a trick that genuinely lifts the bowl; a food writer
feels it arrive through aroma, texture, heat and taste. The upgrade
is one egg and one technique (swirl, don't stir): the cheapest
ingredient in the kitchen, applied the slow way, is what makes the
bowl read as restaurant-grade instead of dressed-up instant.
"""

import os

LINE = (
    "Crack one egg into the just-off-the-boil broth and swirl it slow "
    "\u2014 the silk that blooms turns 30-cent noodles into something a "
    "ramen shop would charge $14 for."
)

MAX_CHARS = 180


def main() -> None:
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, over {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
