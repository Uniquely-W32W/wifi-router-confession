"""Writes one deadpan router confession to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "I don't crash at midnight \u2014 I clock out, because \"one last episode\" "
    "has meant season three every night since March, and even my blinking "
    "light needs boundaries."
)

MAX_CHARS = 280


def check(line: str) -> str:
    """The bounty wants exactly one line within the character limit."""
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, limit {MAX_CHARS}"
    return line


def main() -> None:
    out_dir = Path("/output") if os.path.isdir("/output") else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
