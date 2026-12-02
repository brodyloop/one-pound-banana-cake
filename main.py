#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe — one pound each of flour,
butter, sugar, eggs and very ripe bananas, amounts in pounds and grams, with
mixing and baking steps, two variation ideas and three fail-proof tips —
to /output/entry.txt (UTF-8, 1-1000 characters).
"""

import os

RECIPE = """1 lb (454 g) each: flour, butter, sugar, eggs (about 8), very ripe bananas (4); plus 1 tsp baking soda, 1 tsp vanilla, pinch of salt.
1. Heat oven to 175°C (350°F). Grease and line a 2 lb loaf tin.
2. Cream butter and sugar until pale and fluffy, 3 minutes.
3. Beat in eggs one at a time, then vanilla.
4. Mash bananas with a fork; stir in.
5. Fold in flour, soda and salt until just combined.
6. Bake 50-60 min until golden and risen; a skewer comes out clean.
7. Cool 10 min in tin, then turn out. Slice thick: tender golden crumb, warm banana aroma, deep caramel banana flavour.
VARIATIONS: 1) 100 g dark-chocolate chunks + 75 g toasted walnuts stirred in. 2) Spiced streusel top: 50 g flour, 50 g butter, 50 g brown sugar, 1 tsp cinnamon, mixed and scattered on before baking.
TIPS: Use black-speckled bananas: riper means stronger banana flavour. Stop mixing the moment flour disappears, or the crumb turns tough. Browning fast? Tent loosely with foil for the last 15 min, for an even rise.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("wrote /output/entry.txt (%d chars)" % len(RECIPE))


if __name__ == "__main__":
    main()
