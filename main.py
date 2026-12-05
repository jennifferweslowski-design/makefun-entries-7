"""Exactly one word: apricity, the sun's warmth on a winter's day."""

from pathlib import Path

WORD = "apricity"


def main() -> None:
    if len(WORD.split()) != 1 or not WORD.isalpha() or WORD != WORD.lower():
        raise ValueError("entry must be a single lowercase word")
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(WORD + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
