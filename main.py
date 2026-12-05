"""The router's alibi, spoken in its own voice."""

from pathlib import Path

ALIBI = (
    "In my defence, I held on through three meetings; dropping you right "
    "before 'any questions?' was mercy, not malfunction."
)


def main() -> None:
    if len(ALIBI) + 1 > 140 or "\n" in ALIBI:
        raise ValueError("alibi must be one line under the limit")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ALIBI + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
