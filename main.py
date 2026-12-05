"""Cat's honest review: one line, 120 characters at most."""

from pathlib import Path

REVIEW = (
    "Three stars: meals run late, doors open only after screaming, "
    "the laptop-bed is warm, and 3am zoomies are still banned."
)


def main() -> None:
    if "\n" in REVIEW or REVIEW != REVIEW.strip() or len(REVIEW) + 1 > 120:
        raise ValueError("review must be one trimmed line within the cap")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
