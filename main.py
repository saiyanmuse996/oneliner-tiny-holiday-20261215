"""A tiny holiday for today: Second-Sock Day."""

import os

ENTRY = (
    "Second-Sock Day: wear your odd sock proudly all day, thank the dryer "
    "for the mystery, and give its missing twin a tiny toast."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
