"""Donut Duel entry: one complete donut recipe for 1 kg flour.

Writes the full recipe text to /output/entry.txt for judging.
The recipe gives exact amounts, timed kneading, proofing and
frying steps, two topping variations and three reliable tips.
"""

import os

ENTRY = """Golden 1-kg Donuts: Soft, Fluffy, Never Greasy
Makes 28 donuts.
1 kg high-protein flour, 11 g instant yeast, 110 g sugar, 18 g salt, 3 eggs (150 g), 360 ml warm milk (40°C), 80 g soft butter.
1. Bloom yeast + 1 tbsp sugar in warm milk, 5 min till foamy.
2. Mix flour, sugar, salt; add eggs and yeast milk; knead 8 min till smooth.
3. Knead in butter bit by bit, 8–10 min till paper-thin stretch; rest 10 min to relax strong gluten.
4. Proof 60–75 min at 26–28°C till doubled.
5. Roll 12 mm, cut 9 cm rings; proof 30–40 min till puffy (poke springs back slowly).
6. Fry at 175°C, 60–75 sec a side, till deep golden; drain 5 min.
Toppings: (1) Vanilla glaze: 200 g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip warm. (2) Cinnamon sugar: toss warm donuts in 100 g sugar + 2 tsp cinnamon.
Tips: (1) Hold oil at 175°C: cooler = greasy, hotter = raw inside. (2) Never over-proof past 40 min or rings collapse in oil. (3) Glaze warm, store airtight; reheat 10 sec in microwave for just-fried softness."""

assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
