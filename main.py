#!/usr/bin/env python3
"""Houseplant's one-line complaint after a week without water."""

import os

LINE = (
    "hey, it's your houseplant. day 7 without water — I've started "
    "legally identifying as a tumbleweed, and the cactus has agreed to testify."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
