"""Apology after the wrong fix, in one short line."""

import os

APOLOGY = (
    "I was so sure I'd fixed it that I closed the ticket and named the "
    "release after myself; sorry, the bug has since been promoted."
)


def send() -> None:
    if len(APOLOGY) >= 200 or "sorry" not in APOLOGY:
        raise ValueError("apology must say sorry, in one line under the cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(APOLOGY + "\n")


if __name__ == "__main__":
    send()
