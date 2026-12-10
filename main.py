#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line to /output/entry.txt: the sentence mom repeats at every
dinner, word for word the way she says it. Deterministic, stdlib only:
no network, no randomness, no clock, no model call.
"""

import os

ENTRY = (
    "Eat first, nak, the rice is getting cold \u2014 your father finished "
    "his second plate before the seven o'clock news, and I will count "
    "every grain you leave like a debt you owe this house."
)


def main() -> None:
    # Gate self-check: 1-200 characters, single line, non-blank.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of gate"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
