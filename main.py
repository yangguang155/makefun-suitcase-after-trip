#!/usr/bin/env python3
"""Suitcase-after-trip entry: emit one spoken line for the bounty runner."""

import os
from pathlib import Path

LINE = (
    "'Tomorrow,' you said on Sunday, Maya — it's day seven by the door, "
    "my left pocket still holds your damp swimsuit, and the cat has "
    "claimed me as furniture."
)


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
