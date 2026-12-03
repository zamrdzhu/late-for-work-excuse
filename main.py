#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse.

Prints the entry (one line) to stdout and writes it to /output/entry.txt
for the make.fun judge to read.
"""

import os

ENTRY = "Sorry I'm late \u2014 my dog buried my car keys in the garden, then sat on the hole like a smug landlord collecting rent."
# Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters.
# This entry is 116 characters, one line, no setup it cannot pay off.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
