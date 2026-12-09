#!/usr/bin/env python3
"""Best Excuse Wins: write one killer excuse for missing a deadline.

Deterministic: the same single sentence is written on every run.
Standard library only; no network, no environment variables, no randomness.
"""

import os

EXCUSE = (
    "I had it ready at noon, then spent six hours in a meeting "
    "about why the report was late, which made the report late."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
