#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — writes the recipe to entry.txt."""
import os

RECIPE = """ONE-POUND BANANA CAKE
Heat oven to 175°C (350°F); butter and flour a 9x5 in loaf tin.
Mash 1 lb (453 g) very ripe black-skinned bananas till smooth.
Cream 1 lb (453 g) butter with 1 lb (453 g) sugar 4 min till pale and fluffy; beat in 1 lb (453 g) eggs, about 8, one at a time, plus 1 tsp vanilla.
Fold in 1 lb (453 g) flour sifted with 1 tsp baking powder and 1/2 tsp salt, in 3 goes with the banana; stop when no flour shows.
Into the tin, level, bake 60-70 min till deep gold; skewer comes out clean.
Cool 15 min, turn out, slice warm: tight, buttery, moist, flecked-gold crumb; banana in every bite.
VARIATIONS: (1) Chocolate swirl - 100 g dark chocolate chunks in half the batter. (2) Spiced crumb - 50 g brown sugar, 30 g pecans, 1 tsp cinnamon on top.
TIPS: (1) Moist crumb - black-skinned bananas only; underripe fruit bakes dry. (2) Even rise - cream the full 4 min; pale, doubled butter means trapped air. (3) Banana flavour - mash, don't puree: lumps bake into sweet banana pockets.
"""

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
