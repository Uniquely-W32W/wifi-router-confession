"""Writes one deadpan router confession to /output/entry.txt."""

import os

LINE = (
    "I don't crash at midnight \u2014 I clock out, because \"one last episode\" "
    "has meant season three every night since March, and even my blinking "
    "light needs boundaries."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
