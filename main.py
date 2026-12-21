"""Grandpa's Funniest One-Liner entry for make.fun.

Writes the one-liner to /output/entry.txt, creating the output
directory first when it does not exist yet.
"""

import os

LINE = (
    "Tell your mother I ate the last slice of pie. "
    "It was going bad, and I saved this family. - Grandpa"
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Create the parent directory of the output file (not just a
    # hardcoded folder) so the write never fails on a fresh runner,
    # and pin UTF-8 + "\n" newlines so the entry is byte-stable
    # across platforms.
    parent = os.path.dirname(os.path.abspath(OUTPUT_PATH))
    os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
