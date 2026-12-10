#!/usr/bin/env python3
"""Donut Duel entry (program/v1).

Writes one donut recipe — exact amounts, a timed method, and a glaze —
to /output/entry.txt. Fully deterministic: no randomness, no clock, no
network, no input files. The recipe text is a fixed constant.
"""

import os

RECIPE = """Brown-Butter Brioche Donuts, Matcha Glaze \u2014 makes 12.

DOUGH: 500g bread flour, 7g instant yeast, 60g caster sugar, 10g fine salt, 2 large eggs (about 100g), 240ml whole milk, 60g brown butter, 1 tsp vanilla extract.
GLAZE: 150g icing sugar, 2 tsp matcha, 3 tbsp warm milk, 20g melted butter, pinch of salt.

1. Warm the milk to 38\u00b0C. Stir in the yeast and 1 tsp sugar; rest 5 min until foamy.
2. Mix flour, sugar and salt. Add the milk mixture, eggs and vanilla; knead 8\u201310 min until smooth and stretchy.
3. Knead in the brown butter, 1 tbsp at a time, 3 min more. Cover and rise 60\u201390 min until doubled.
4. Roll 1.5cm thick; cut twelve 8cm rings with a 3cm hole. Reroll the scraps once. Proof 30\u201340 min until puffy.
5. Fry in oil at 175\u00b0C, 60\u201375 seconds a side, until deep gold; a 2cm cube of bread browns in 30 seconds. Drain 1 min on a rack.
6. Whisk the glaze smooth, thinning with milk 1 tsp at a time if needed; dip the tops of the warm donuts. Rest 10 min to set. Best eaten the same day."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
