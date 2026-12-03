#!/usr/bin/env python3
"""Name the Final Boss - entry program.

Writes one original final-boss name to /output/entry.txt.
The program takes no input and needs no network.
"""

import os

NAME = "Threnody"


def validate_name(name: str) -> None:
    """Check the name against the competition's entry gate.

    The gate requires UTF-8 text, 1-60 characters, and 1-3 words.
    Exits non-zero with an error instead of writing a bad entry.
    """
    try:
        name.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("error: name is not valid UTF-8")
    if not 1 <= len(name) <= 60:
        raise SystemExit(
            f"error: name must be 1-60 characters, got {len(name)}"
        )
    if not 1 <= len(name.split()) <= 3:
        raise SystemExit(
            f"error: name must be 1-3 words, got {len(name.split())}"
        )


def main() -> None:
    validate_name(NAME)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
