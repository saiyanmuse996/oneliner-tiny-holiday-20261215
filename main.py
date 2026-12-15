"""Warm Mug Day: a holiday anyone can celebrate before breakfast ends."""

import os

ENTRY = "Warm Mug Day: hold your drink with both hands for the first minute and let that be the whole ceremony."


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 140
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
