# Gate: entry.txt is 1-1000 chars, UTF-8, not only whitespace (judge reads it pairwise).
"""Entrypoint that writes a single complete recipe to the specified output directory."""

import os
from pathlib import Path

RECIPE = """One-Pan Loaded Egg And Cheese Toastie
Serves 1 - 10 minutes - about 30g protein
Ingredients:
2 eggs
2 slices bread
30g cheese
50g frozen veg
1 tsp butter
A pinch of salt and pepper
Steps:
1. Melt butter in a pan over medium heat, add frozen veg, and cook until tender.
2. Crack both eggs into the pan, scramble them loosely with the veg, then sprinkle the cheese over the top so it melts.
3. Place both slices of bread in the pan, piling the cheesy scrambled veg onto one slice.
4. Top with the second slice of bread and press down firmly with a spatula.
5. Toast for two minutes per side until the bread is golden brown and cheese melts.
Tip: Pressing the sandwich down ensures the filling binds the bread slices together securely."""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    content = RECIPE + "\n"

    if not (1 <= len(content) <= 1000 and content.strip()):
        raise ValueError("Content length or format is invalid.")

    output_path.write_text(content, encoding="utf-8")

    print(output_path)
    print(len(content))


if __name__ == "__main__":
    main()
