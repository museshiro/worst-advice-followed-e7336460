#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty."""

import os

ENTRY = (
    '"Play hard to get," my brother said. '
    "I waited 3 days to text back; "
    "she used them to get engaged to my best man."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
