"""Fridge Raid Breakfast entry: The 8-Minute Green Egg Toast.

The recipe text below is fixed and must be emitted word for word, so it
lives in a single constant that both the file writer and stdout use.
"""
import os
from pathlib import Path

RECIPE = """THE 8-MINUTE GREEN EGG TOAST (serves 1, about 24 g protein)
You need: 2 eggs, 1 thick slice of bread, 60 g frozen peas, 3 tbsp Greek yogurt, 1 tsp oil or a knob of butter, salt, black pepper, chilli flakes if you have them.
1. Peas into a dry frying pan on medium heat with 2 tbsp water; 2 minutes, until bright green and hot. Tip onto a plate.
2. Same pan: oil in, bread in. Fry 1 minute per side until golden, then push it to the edge of the pan.
3. Crack both eggs into the empty side of the pan. Lid on if you have one; 2 to 3 minutes, until the whites are set and the yolks still wobble.
4. Slide the toast onto a plate, eggs on top, peas over everything, yogurt in three spoonfuls.
5. Salt, plenty of pepper, chilli flakes. Eat standing at the counter, like everyone does.
Protein: eggs about 12 g, yogurt 5 g, peas 3 g, bread 4 g - about 24 g in total. One pan, no chopping, nothing to buy.
"""

OUTPUT_FILE = "entry.txt"


def output_dir() -> Path:
    # The contest runner sets MAKEFUN_OUTPUT_DIR; /output is the standalone default.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    target = output_dir()
    # The runner may hand us a path that doesn't exist yet, so create it
    # first; exist_ok keeps repeat runs harmless.
    target.mkdir(parents=True, exist_ok=True)
    (target / OUTPUT_FILE).write_text(RECIPE, encoding="utf-8")
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
