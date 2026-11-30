#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting - make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse for
skipping a meeting. Pure standard library, deterministic: every
run writes the exact same line.

Why this line: it sounds like something a person would really
say, it is deadpan rather than loud, and the joke is a small
reversal - the calendar, the tool meant to organise your day,
is the opponent, and it cheats by booking the meeting during
lunch.
"""

import os

ENTRY = "Can't make it \u2014 my calendar and I had a disagreement, and it won by booking this meeting during my lunch."


def main() -> None:
    # The sealed gate accepts 1-140 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
