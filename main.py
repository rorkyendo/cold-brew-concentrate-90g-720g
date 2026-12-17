#!/usr/bin/env python3
"""Write one cold brew concentrate recipe (<=180 characters)."""
import os
import sys

RECIPE = (
    "90g medium-roast coffee, coarse breadcrumb grind + 720g 20°C water (1:8). "
    "Stir 10s, cover jar, steep 16h. Paper-filter; never squeeze bitter fines. "
    "Dilute 1:1 with water over ice."
)


def output_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def validate(recipe: str) -> None:
    # Gate: 1-180 UTF-8 characters, not only whitespace.
    assert 1 <= len(recipe) <= 180, len(recipe)
    assert recipe.strip()
    # Ratio precision: 90g coffee x 8 = 720g water; 1:1 dilution -> 1:16 cup.
    assert 90 * 8 == 720
    for required in ("90g", "720g", "1:8", "breadcrumb", "16h", "1:1",
                     "never squeeze"):
        assert required in recipe, required


def main() -> None:
    validate(RECIPE)
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
