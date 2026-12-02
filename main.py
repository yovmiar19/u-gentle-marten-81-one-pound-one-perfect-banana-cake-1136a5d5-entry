"""One Pound, One Perfect Banana Cake.

Writes the recipe to /output/entry.txt (UTF-8, at most 1000 characters).
"""

import os

RECIPE = """One Pound, One Perfect Banana Cake

1 lb (454 g) each of plain flour, soft butter and caster sugar; 9 large eggs (1 lb/454 g, no shells); 4 very ripe bananas, peeled (1 lb/454 g, 2 cups mashed). 2 tsp baking soda, 1 tsp salt, 2 tsp vanilla.

1. Heat oven to 350\u00b0F (175\u00b0C); grease two 9x5-in loaf pans.
2. Cream butter and sugar 4-5 min until pale and fluffy.
3. Add eggs one at a time, then vanilla and bananas.
4. Fold in flour, soda and salt until just smooth.
5. Bake 60-70 min; skewer clean, top springs back. Cool 15 min in pan, then on a rack.

Golden, crackled top; tender, buttery crumb; deep caramel-banana aroma.

Variations: Chocolate swirl - fold in 100 g dark-chocolate chunks, swirl 2 tbsp cocoa through half. Streusel - brown sugar, cinnamon and walnuts on top.

Tips: Use black-spotted bananas: starch turned to sugar, so the crumb stays moist. Cream well, never over-mix the flour, or the cake sinks. Mash 3 bananas in, slice the 4th on top - banana flavour in every bite.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("chars:", len(text))


if __name__ == "__main__":
    main()
