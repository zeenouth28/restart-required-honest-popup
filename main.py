#!/usr/bin/env python3
"""Entry program for make.fun competition
u-bryanphan-restart-required-to-update-the-honest-one-38780de7
("Restart Required to Update: The Honest One-Line Popup").

Writes one original, brutally honest 'Restart Required to Install
Updates' popup line to /output/entry.txt. The line is written from
scratch for this competition; it is not copied from any other entry.
"""

import os

ENTRY_LINE = (
    "Restart required to install updates. We waited for the last line "
    "of your apology email \u2014 40 tabs open, autosave off since March, "
    "and your boss already typing back. [Restart now] [Lose it all]"
)


def validate(line: str) -> str:
    """Enforce the competition gate: one plain-text line, 1-199 chars."""
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 199, f"entry length {len(line)} out of range"
    return line


def main() -> None:
    line = validate(ENTRY_LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
