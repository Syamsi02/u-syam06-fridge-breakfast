import os

ENTRY = """Dorm Power Oats & Eggs — 10 minutes, about 32 g protein, under $2.

Ingredients: 2 eggs, 40 g oats, 150 g Greek yogurt, 1 slice bread, a handful of frozen mixed veg, a pinch of salt, 1 tsp oil.

1. Boil the kettle; pour oats into a bowl with 100 ml hot water, cover 3 minutes.
2. Heat oil in the pan on medium; fry the frozen veg 2 minutes.
3. Crack in the eggs, scramble gently for 2 minutes until just set.
4. Toast the bread; spoon yogurt over the oats.
5. Plate everything, salt to taste, eat while hot.

Protein: ~32 g per serving (eggs 12 g, yogurt 15 g, oats 5 g). One pan, one hob, no fancy gear."""

assert ENTRY.strip() and len(ENTRY) <= 1000, "entry fails the gate"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
