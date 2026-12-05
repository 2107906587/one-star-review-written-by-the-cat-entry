#!/usr/bin/env python3
"""Entry program for the make.fun bounty "One-Star Review, Written by the Cat".

Writes the entry line to /output/entry.txt (UTF-8) and prints it.
"""

import os

ENTRY = "One star. My human types all day, feeds me late, and calls this a home office. I live here. I demand a refund in tuna."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
