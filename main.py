#!/usr/bin/env python3
"""Entry for make.fun: Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt.
"""

import os

ENTRY = "small refactor: 214 files, one variable renamed, zero regrets, please don't review"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
