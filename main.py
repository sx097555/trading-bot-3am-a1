#!/usr/bin/env python3
"""Funniest 3 AM Trading Bot Status Line entry."""

import os

ENTRY = "03:00 status: +0.4%, stop intact, 0 trades. I declined 11 'perfect' setups out of respect for your rent money. Sleep. You're welcome."


def main() -> None:
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
