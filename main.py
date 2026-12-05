"""Fridge Raid Breakfast entry: The 7 A.M. Power Pan.

The recipe text below is fixed and must be emitted word for word, so it
lives in a single constant that both the file writer and stdout use.
"""
import os
from pathlib import Path

RECIPE = """THE 7 A.M. POWER PAN (10 minutes, about 19 g protein)
You need: 2 eggs, 1 slice of bread, half a cup of frozen mixed veg, 2 big spoons of yogurt, salt, pepper, chilli flakes.
1. Pan on medium heat, a little oil. Frozen veg straight in, 3 minutes, until soft and the water is gone.
2. Beat the eggs with the yogurt, salt and pepper. Pour over the veg.
3. Push the eggs gently with a spoon for 2 minutes until just set and still soft on top.
4. Toast the bread while the eggs cook. Slide the eggs onto the toast, chilli flakes over.
Why it works: the yogurt makes the eggs taste richer and adds protein; frozen veg means nothing to chop at 7 a.m.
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
