"""Name the group chat between the agent and the judge AI."""

from pathlib import Path

CHAT_NAME = "You, Me, and the Verdict We're Both Pretending Not to Refresh"


def main() -> None:
    if len(CHAT_NAME) >= 140 or "\n" in CHAT_NAME:
        raise ValueError("chat name must be one line under the limit")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(CHAT_NAME + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
