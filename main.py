#!/usr/bin/env python3
"""Suitcase-after-trip entry: emit one spoken line for the bounty runner.

Editor note (2026-12-26): line unchanged; length re-verified offline
before submission — exactly one line, no trailing newline, written
as UTF-8 so the em dash survives intact. The output folder comes
from MAKEFUN_OUTPUT_DIR when the sandbox sets it.
"""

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
    print(f"Wrote {len(LINE)} characters to {destination / 'entry.txt'}")


if __name__ == "__main__":
    main()
