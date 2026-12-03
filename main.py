#!/usr/bin/env python3
"""Name the Final Boss - entry program.

Writes one original final-boss name to /output/entry.txt.
The program takes no input and needs no network.
"""

import os

NAME = "Threnody"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
