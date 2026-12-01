#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line (make.fun, program/v1).

Writes one original one-line defense of a weird food combination to
/output/entry.txt. Deterministic: the same line on every run.
"""

import os

LINE = (
    "Fries in a milkshake aren't a mistake, they're a system: "
    "hot salt meets cold cream, the fry stays crisp just long enough, "
    "and sweet and salty shake hands."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
    # not only white space, and a single line.
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert LINE.strip() and "\n" not in LINE, "entry must be one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
