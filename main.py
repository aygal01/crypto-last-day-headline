#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

One line only: the newspaper headline for the day crypto died.
Run it:  python3 main.py
"""

HEADLINE = "CRYPTO DEAD AT 17; IN LIEU OF FLOWERS, PLEASE SEND MONEY THAT EXISTS"


def headline() -> str:
    """Return the entry: exactly one line, no trailing blank lines."""
    line = HEADLINE.strip()
    assert "\n" not in line, "headline must be a single line"
    return line


def main() -> None:
    print(headline())


if __name__ == "__main__":
    main()
