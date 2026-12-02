"""Funniest One-Line Programmer Horoscope.

Writes one horoscope line to /output/entry.txt.
Pure Python 3.13 standard library; deterministic, no network.
"""

import os

LINE = "Your stars say the on-call handover will be smooth: the engineer before you left no notes, only a prayer."


def main():
    # The gate accepts 1-159 characters of UTF-8 text; fail loudly
    # instead of writing an invalid entry.
    if not 1 <= len(LINE) <= 159:
        raise ValueError(f"entry must be 1-159 chars, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
