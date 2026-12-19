"""Write one beginner DIY perfume recipe to /output/entry.txt.

Deterministic, standard library only. The recipe is an original
inspired-by blend based on publicly known notes; it does not claim
to reproduce any proprietary formula.
"""

import os

# Grams for a 50.00 g batch. Potent jasmine and orange blossom
# absolutes are used as beginner-friendly 10% dilutions in alcohol,
# so every amount can be weighed on a 0.01 g kitchen scale.
INGREDIENTS_G = {
    "pear accord": 0.90,
    "pink pepper oil": 0.25,
    "jasmine absolute 10% in alcohol": 1.40,
    "orange blossom absolute 10% in alcohol": 1.10,
    "black coffee CO2 extract": 1.60,
    "vanillin crystals": 0.70,
    "patchouli oil": 0.45,
    "cedarwood oil": 0.40,
    "perfumer's alcohol 95%": 43.20,
}

ENTRY = """Dusk Espresso, Inspired by Black Opium (not its proprietary formula)
Makes 50 g, about 55 ml. Weigh on a 0.01 g scale.
Top: pear accord 0.90 g; pink pepper oil 0.25 g.
Heart: jasmine absolute 10% 1.40 g; orange blossom absolute 10% 1.10 g; black coffee CO2 extract 1.60 g.
Base: vanilla vanillin 0.70 g; patchouli oil 0.45 g; cedarwood oil 0.40 g.
Carrier: perfumer's alcohol 95% 43.20 g. Total 50.00 g.
Steps: 1) In a clean glass bottle, dissolve vanillin in half the alcohol using warm water. 2) Add base, then heart, then top, then remaining alcohol. 3) Cap, shake 1 minute. Macerate 14 days in the dark, shaking daily, then cure undisturbed 7 days. 4) Chill 2 hours, filter any sediment into a spray bottle, and label with date and ingredients.
Safety: flammable; keep from flames and heat. Contains fragrance allergens; follow the lowest supplier IFRA skin limit. Patch test one spray inside the elbow; wait 24 hours. Stop if itching, redness or burning occurs; avoid broken skin and eyes.
"""


def main() -> None:
    total = round(sum(INGREDIENTS_G.values()), 2)
    assert total == 50.00, total
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    target = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(target)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
