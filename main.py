"""Entry for the make.fun contest "The Funniest Gym Excuse".

Writes the one-line gym excuse to /output/entry.txt.
"""

import os

LINE = "I can't work out today — my couch filed a missing person report the last time I left."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
