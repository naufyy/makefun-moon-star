"""The Moon Gets One Star — writes a one-star review of the Moon to /output/entry.txt."""

import os

ENTRY = (
    "1 star. Same face for 4 billion years. Refuses to rotate, refuses to update. "
    "Even my fridge has a new side."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
