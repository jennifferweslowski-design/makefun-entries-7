"""Late-for-work excuse, kept to a single line."""

import os

EXCUSE = (
    "Sorry I'm late: the neighbour's toddler hid my keys in the freezer, "
    "and I found them when the peas started jingling."
)


def emit() -> None:
    if len(EXCUSE) >= 120 or "\n" in EXCUSE or not EXCUSE.startswith("Sorry"):
        raise ValueError("excuse must open with an apology, one line, under cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    emit()
