#!/usr/bin/env python3
"""Print a one-line excuse for an overbuilt hello-world config."""

import os


ENTRY = (
    "I added a 400-line config just to print 'hello world'—"
    "now my insecurity is version-controlled."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
