#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one original one-liner about Wi-Fi passwords to /output/entry.txt.
Standard library only.
"""

import os

JOKE = (
    "Our Wi-Fi password is on a sticky note under the router "
    "\u2014 the most secure thing in my house is a piece of paper."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
