#!/usr/bin/env python3
"""Write one honest warning label for a human being to /output/entry.txt."""

import os

LABEL = (
    "Warning: contents gain total confidence from five minutes of "
    "research and retain the confidence long after losing the facts."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LABEL + "\n")


if __name__ == "__main__":
    main()
