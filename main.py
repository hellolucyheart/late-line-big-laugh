#!/usr/bin/env python3
"""Late Line, Big Laugh.

The entry program for make.fun's "Late Line, Big Laugh" bounty.
It writes exactly one line to /output/entry.txt: the funniest excuse
for being late to work.

The line is fixed, deterministic and written with no trailing newline,
so the file holds exactly the excuse and nothing else. It is 1-140
characters, plain UTF-8 text, as the bounty gate requires.

The joke is a pair of house keys that behaved like a protected
witness: they vanished at the worst possible moment and only turned
up after the damage was done. It reads like a real message to a boss,
the premise is fresh (no traffic jam, no alarm that never rang, no
dog ate anything), and the punch lands on the last words — the bus
is already gone.

Run:  python3 main.py
"""

import os

# The excuse is built from two beats so the joke's shape stays visible
# in the code: an ordinary setup (left the house on time) and the twist
# (the keys behaved like a protected witness). Keeping the beats apart
# makes the line easy to retune without touching the writer below.
SETUP = "Sorry I'm late \u2014 I left on time, but "

TWIST = (
    "my keys went into witness protection and only resurfaced "
    "once I'd already missed the bus."
)

# The excuse, in the texter's own voice: a deadpan message to the boss.
# The setup is ordinary (left the house on time) and the twist is the
# keys going into "witness protection": an everyday object suddenly
# treated like a federal case, which is why the bus was missed.
# 126 characters, one line, no trailing newline, well inside the
# 140-character gate.
EXCUSE = SETUP + TWIST

OUTPUT_PATH = "/output/entry.txt"


def build_excuse() -> str:
    """Assemble the excuse and check it against the bounty gate."""
    excuse = EXCUSE
    if not 1 <= len(excuse) <= 140:
        raise ValueError(
            "excuse must be 1-140 characters, got %d" % len(excuse)
        )
    if excuse != excuse.strip():
        raise ValueError("excuse must not start or end with whitespace")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be a single line")
    return excuse


def main() -> None:
    """Write the excuse to /output/entry.txt, exactly as it stands."""
    excuse = build_excuse()

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(excuse)


if __name__ == "__main__":
    main()
