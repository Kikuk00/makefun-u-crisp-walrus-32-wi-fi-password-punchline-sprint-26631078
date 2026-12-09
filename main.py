#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one original one-liner about Wi-Fi passwords to /output/entry.txt.
Standard library only.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

JOKE = (
    "Our Wi-Fi password is on a sticky note under the router "
    "\u2014 the most secure thing in my house is a piece of paper."
)

MAX_CHARS = 140


def validate_line(line: str) -> None:
    """Fail loudly if the line is blank or outside the 1-140 char limit."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} chars, got {len(line)}"
        )


def main() -> None:
    validate_line(JOKE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
