#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one short pitch for a 1 kg high-protein pizza recipe to
/output/entry.txt. Deterministic: the same pitch on every run.
Python 3.13 standard library only. No network, no randomness,
no clock reads.

Protein math behind the pitch (all believable, sums to ~150 g):
300 g flour ~30 g + 200 g Greek yogurt ~20 g + 150 g mozzarella
~33 g + 220 g chicken ~68 g + 120 g tomato sauce ~1 g.
"""

import os

PITCH = "One kilo of pizza, 150 g of protein, zero apology: a dough of 300 g flour and 200 g Greek yogurt, 150 g mozzarella melted to strings, 220 g garlicky chicken and 120 g tomato sauce, baked at 250°C for 12 minutes until the crust blisters. Slice it, and the fourth slice still tastes like the first — your gym bag will never believe a pizza did this."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
