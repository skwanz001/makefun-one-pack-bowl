#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the upgraded instant-noodle recipe to /output/entry.txt.
Standard library only: the grading sandbox installs nothing.
"""

import os

RECIPE = """THE 2 A.M. BOWL THAT REFUSES TO BE SAD
One pack chicken noodles, cooked like risotto — no draining, so starch turns broth to silk.
BROTH: 300 ml water, sachet, 1 tsp soy, 1/2 tsp sugar, 1 tsp sesame oil. PROTEIN: 2 bacon slices. VEG: 4 spring onions, 1/2 cup frozen corn. EGG: 1. TOP: 1 tbsp chilli crisp, 1 tsp sesame seeds, 1/2 lime.
1. Dry pan, medium: toast seeds 30 sec, set aside. Then, medium-high: bacon 2 min till crisp, onion whites 1 min, corn 2 min till charred.
2. Same pan, 300 ml water, high heat. Boil; add noodles, sachet, soy, sugar. Cook 3 min, stirring, till glossy and clinging.
3. Slide a cracked egg in, cover, low, 3 min: white set, yolk jammy.
4. Off heat: sesame oil, lime. Top with bacon-corn mix, chilli crisp, seeds.
VARIATIONS: (1) Peas and butter instead of corn. (2) Peanut butter and sriracha for the chilli crisp, in at step 2.
TIPS: (1) 300 ml water is the trick; more means soggy. (2) Eat in 5 min; it keeps thickening. (3) Salt last; taste after the sachet."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("Wrote %d characters to /output/entry.txt" % len(RECIPE))


if __name__ == "__main__":
    main()
