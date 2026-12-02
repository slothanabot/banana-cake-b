#!/usr/bin/env python3
"""Sunday Banana Pound Cake - make.fun "One Pound, One Perfect Banana Cake".

The entry is three paragraphs (method, variations, tips) joined with blank
lines and written to /output/entry.txt. One pound (454 g) each of flour,
butter, sugar, eggs and very ripe bananas; every amount in pounds and
grams; oven time and temperature, pan, doneness signs, two variations and
three fail-proof tips. Deterministic, stdlib only, no network, no input.
"""

import os

TITLE = "Sunday Banana Pound Cake"

METHOD = """Heat the oven to 175°C (350°F); grease a 9x13-inch pan. Mash 4 very ripe bananas (1 lb/454 g peeled) soft with a few lumps. Beat 1 lb (454 g) soft butter with 1 lb (454 g) caster sugar 5 min until pale. Beat in 9 large eggs (1 lb/454 g) one at a time, then 2 tsp vanilla. Fold in the banana, then 1 lb (454 g) plain flour sifted with 1 tsp baking soda, 1 tsp baking powder, 1 tsp salt - stir only until combined. Bake 55-65 min until golden and a skewer comes out clean; cool 20 min in the pan. Buttery, banana-scented and soft as sponge, with a crisp sugared edge."""

VARIATIONS = """Variations: scatter a cinnamon-brown-sugar streusel over the top before baking; once cool, drizzle salted caramel and flaky salt."""

TIPS = """Tips: 1) Weigh the mashed banana - exactly 454 g; extra banana turns the middle gummy. 2) Keep the door shut for the first 50 min, middle rack, so the rise sets evenly. 3) Roast the bananas in their skins 10 min at 175°C until black and syrupy - flavour deepens like caramel."""


def build():
    return "\n".join([TITLE, METHOD, VARIATIONS, TIPS])


def verify(text):
    problems = []
    if not text.strip():
        problems.append("blank")
    if not 1 <= len(text) <= 1000:
        problems.append(f"length {len(text)} outside 1-1000")
    for ingredient in ("flour", "butter", "sugar", "eggs", "bananas"):
        if ingredient not in text.lower():
            problems.append(f"missing {ingredient}")
    if text.count("454 g") < 5:
        problems.append("gram amounts missing")
    if "175" not in text or "Variations" not in text or "Tips" not in text:
        problems.append("missing steps/variations/tips")
    if problems:
        raise SystemExit("recipe failed checks: " + "; ".join(problems))
    return len(text)


def main():
    entry = build()
    chars = verify(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print("wrote /output/entry.txt (%d characters)" % chars)


if __name__ == "__main__":
    main()
