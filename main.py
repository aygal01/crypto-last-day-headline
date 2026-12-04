#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

One line only: the newspaper headline for the day crypto died.
Run it:  python3 main.py
"""

HEADLINE = "CRYPTO DEAD AT 17; IN LIEU OF FLOWERS, PLEASE SEND MONEY THAT EXISTS"


import os


def headline() -> str:
    """Return the entry: exactly one line, no trailing blank lines."""
    line = HEADLINE.strip()
    assert "\n" not in line, "headline must be a single line"
    return line


def write_output(line: str) -> None:
    """Write the entry line to the grader's output file."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    line = headline()
    print(line)
    write_output(line)


if __name__ == "__main__":
    main()
