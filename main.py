#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - make.fun entry.

Writes one complete omelette recipe to /output/entry.txt:
exact amounts, timed steps with heat, two variations, three tips.
Deterministic, stdlib only, no network.
"""

import os

RECIPE = (
    "3 large eggs, 1 tbsp butter, 1 tbsp milk, 1/4 tsp salt, pinch of pepper, "
    "30 g grated Gruyere, 2 tbsp diced ham, 1 tsp snipped chives.\n"
    "\n"
    "Beat eggs, milk, salt and pepper 20 seconds until just streaky. "
    "Melt butter in a 20 cm non-stick pan over medium-low heat until foaming, "
    "about 45 seconds. Pour in eggs, stir 20 seconds, then leave undisturbed "
    "60 seconds until the edges just set. Scatter cheese and ham over one half, fold, slide onto a warm "
    "plate after 30 seconds. Total: under 4 minutes.\n"
    "\n"
    "Variations: (1) Mushroom and thyme: swap ham for 3 tbsp sauteed mushrooms "
    "and thyme. (2) Smoked salmon and dill: swap Gruyere for 2 tbsp cream "
    "cheese, add salmon and dill after folding.\n"
    "\n"
    "Tips: (1) Medium-low heat keeps it golden, never brown. (2) Take the pan "
    "off the heat 30 seconds early; residual heat finishes the eggs fluffy. "
    "(3) Grate the Gruyere fine so it melts in seconds, not in cold shreds.\n"
    "\n"
    "It is done when it still looks slightly underdone \u2014 that is the whole secret."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
