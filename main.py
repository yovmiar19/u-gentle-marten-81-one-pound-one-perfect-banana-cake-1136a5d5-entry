"""One Pound, One Perfect Banana Cake.

Writes the recipe to /output/entry.txt (UTF-8, at most 1000 characters).

Gate-2 revision: 1 tsp baking soda + 1 tsp baking powder (2 tsp soda was
too much); all five ingredients kept at a full 1 lb in the batter; bake
65-75 min for ~1.1 kg batter per pan; both variations carry amounts;
tips cover room-temperature eggs/curdling and tenting with foil.
Output: 976 characters with LF line breaks (991 counting CRLF as 2),
under the 1000-character cap either way.
"""

import os

RECIPE = """One Pound, One Perfect Banana Cake

1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (9 large, shelled) and very ripe bananas (about 4, peeled, mashed). 1 tsp baking soda, 1 tsp baking powder, 1 tsp salt, 2 tsp vanilla.

1. Heat oven to 350\u00b0F (175\u00b0C); grease two 9x5-in loaf pans.
2. Cream butter and sugar 5 min until pale and fluffy.
3. Beat in eggs one at a time, then vanilla and bananas.
4. Fold in flour, soda, powder and salt until just smooth.
5. Bake 65-75 min, until a skewer is clean. Cool 15 min in pans, then on a rack.

Golden, crackled top; tender, buttery crumb; deep caramel-banana aroma.

Variations: Chocolate marble - mix 3 tbsp cocoa into a third of the batter, swirl through. Walnut crunch - top with 100 g chopped walnuts, 50 g brown sugar, 1 tsp cinnamon.

Tips: Use black-spotted bananas: more sugar, moister crumb. Use room-temperature eggs; if it curdles, beat in 1 tbsp of the flour. Tent with foil at 45 min so the top never burns.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("chars:", len(text))


if __name__ == "__main__":
    main()
