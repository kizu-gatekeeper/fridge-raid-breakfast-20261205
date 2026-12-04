"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete recipe to /output/entry.txt: cheesy egg-oat
fritters made in a single pan in ten minutes, using only basic
fridge staples, with a Greek yogurt topping for extra protein.
"""

import os
from pathlib import Path

RECIPE_LINES = [
    "THE 9AM POWER PAN: Cheesy Egg-Oat Fritters",
    "",
    "1 serving. 10 mins. About $3.50. One pan, one hob.",
    "",
    "Ingredients:",
    "- 2 large eggs",
    "- 40g (1/2 cup) rolled oats",
    "- 120g Greek yogurt (80g batter, 40g to serve)",
    "- 30g grated cheese",
    "- 60g frozen peas or spinach",
    "- 1 tsp oil, pinch of salt, pepper, chilli flakes if you have them",
    "",
    "Steps:",
    "1. Whisk eggs, 80g yogurt, oats, salt and pepper; rest 2 mins so oats soften.",
    "2. Stir in cheese and frozen veg (thaw peas in your fist for 30 secs).",
    "3. Heat oil in a non-stick pan on medium; spoon in 4 fritters, flatten.",
    "4. Fry 3 mins per side until golden with crisp edges and set middles.",
    "5. Stack, dollop on the remaining yogurt and chilli flakes. Eat hot.",
    "",
    "Protein: about 34g per serving (eggs 12g, yogurt 12g, oats 5g, cheese 5g).",
    "Twist: the oats vanish into the fritter, so it eats like a cheesy hash",
    "brown but keeps you full till lunch. No blender, no protein powder,",
    "and only one pan to wash.",
]

MAX_ENTRY_CHARS = 1000


def build_entry_text() -> str:
    """Assemble the recipe and check it against the 1-1000 char gate."""
    text = "\n".join(RECIPE_LINES)
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry text must be 1-{MAX_ENTRY_CHARS} characters")
    return text


def resolve_output_path() -> Path:
    """Honour MAKEFUN_OUTPUT_DIR, falling back to /output/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def write_entry(path: Path | None = None) -> Path:
    target = path or resolve_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_entry_text(), encoding="utf-8")
    return target


def main() -> None:
    written = write_entry()
    print(f"Wrote {written} ({len(build_entry_text())} chars)")


if __name__ == "__main__":
    main()
