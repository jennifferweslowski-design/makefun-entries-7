"""One-pan omelette recipe as plain text, under 1000 characters."""

from pathlib import Path

RECIPE = """Golden Fold Omelette (serves 1)
Beat 3 eggs with 1 tbsp milk, 1/4 tsp salt and a pinch of black pepper until no streaks remain. Warm 1 tsp butter in a 20 cm nonstick pan over medium-low heat until foaming, not brown. Pour in the eggs; wait 20 seconds, then push the edges inward with a spatula, tilting so liquid egg fills the gaps, for 60-90 seconds. When the top is glossy and just set, scatter 30 g grated cheddar and 1 tbsp chopped chives over one half. Fold, slide onto a warm plate, rest 30 seconds.
Variations: (1) Mushroom-spinach: fry 60 g sliced mushrooms 3 minutes first, add a handful of spinach until wilted, then the eggs. (2) Tomato-herb: swap cheddar for 40 g crumbled feta, add 6 halved cherry tomatoes and basil.
Tips: low heat keeps it tender; stop while the centre still shines, carryover finishes it; salt the eggs before cooking so they stay juicy, never press the fold flat."""


def main() -> None:
    if not 1 <= len(RECIPE) + 1 <= 1000:
        raise ValueError("recipe outside the character limit")
    for section in ("Variations:", "Tips:"):
        if section not in RECIPE:
            raise ValueError(f"recipe is missing its {section} section")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
