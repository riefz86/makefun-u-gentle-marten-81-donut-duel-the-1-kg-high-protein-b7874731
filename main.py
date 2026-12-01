#!/usr/bin/env python3
"""Donut Duel entry: writes one complete 1 kg high-protein flour donut
recipe to /output/entry.txt (the sealed gate needs 1-1000 UTF-8 chars).

Recipe design (baker's percentages on 1,000 g flour):
- hydration: 420 ml milk + ~150 g eggs = ~57%, right for an enriched
  donut dough with strong flour; butter 8%, sugar 12%, yeast 1.1%,
  salt 1.5% -- all in the workable range a baker would trust.
- high-protein flour: kneaded to full gluten development, then rested
  before rolling so the strong gluten relaxes instead of springing back.
"""

import os

RECIPE = """1 kg High-Protein Flour Donuts

Ingredients: 1,000 g high-protein flour, 11 g instant yeast, 120 g sugar, 15 g salt, 3 eggs (about 150 g), 420 ml warm milk (40°C), 80 g soft butter, 2 tsp vanilla.

1. Mix flour, yeast, sugar and salt. Add eggs, milk and vanilla; knead 5 minutes.
2. Add butter gradually; knead 10 minutes until smooth and elastic.
3. Cover and proof 60-90 minutes until doubled in size.
4. Punch down, rest 10 minutes to relax the gluten, roll to 1.5 cm thick, cut into rings, proof 30-40 minutes until puffy.
5. Fry in oil at 175°C, 60-90 seconds per side, until golden. Drain on a rack.

Toppings: (1) Sugar glaze — whisk 150 g icing sugar with 3 tbsp milk; dip while warm. (2) Chocolate — dip in 150 g melted dark chocolate with 1 tbsp butter.

Tips: (1) Keep oil at 175°C with a thermometer — hotter burns outside, raw inside; cooler makes greasy donuts. (2) Never over-proof: over-risen rings collapse in the fryer. (3) Drain on a rack, not paper, so the base stays crisp."""

OUT_PATHS = ("/output/entry.txt", "output/entry.txt")


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, len(text.strip())
    text.encode("utf-8")
    for path in OUT_PATHS:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"wrote {path}: {len(text.strip())} chars")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()
