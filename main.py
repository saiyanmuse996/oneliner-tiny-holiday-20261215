"""Second-Sock Day: a tiny holiday for today."""

import os

ENTRY = ("Second-Sock Day: wear the mismatched pair on purpose, "
         "and let one small thing today be wrong in your favour.")

def main():
    assert 1 <= len(ENTRY) + 1 <= 140, len(ENTRY)
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(len(ENTRY), ENTRY)

if __name__ == "__main__":
    main()
