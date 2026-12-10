#!/usr/bin/env python3
"""Writes one single-line joke about robots taking over everyday life.

The joke: a washing machine that has taken over the laundry so completely
it now runs a podcast about the socks it loses -- and outperforms its owner
at the attention economy. Specific chore (laundry / missing socks), fresh
twist (podcast + sponsors), one line, first-read laugh.
"""

import os

JOKE = (
    "My washing machine started a podcast about my missing socks \u2014 "
    "it has more listeners than I have friends, and better sponsors."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
    # not only white space, on a single line.
    assert 1 <= len(JOKE) <= 240, "joke out of gate length"
    assert "\n" not in JOKE and JOKE.strip(), "joke must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
