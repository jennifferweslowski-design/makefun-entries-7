"""Planet Earth v2.0 patch notes in one changelog line."""

import os

PATCH = (
    "v2.0 - Fixed: dropped toast now lands butter-side up. "
    "Regression: rain prefers weekends. Known issue: mosquitoes unpatched."
)


def publish() -> None:
    if len(PATCH) + 1 > 180 or "Known issue:" not in PATCH:
        raise SystemExit("patch line too long or missing its known issue")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PATCH + "\n")


if __name__ == "__main__":
    publish()
