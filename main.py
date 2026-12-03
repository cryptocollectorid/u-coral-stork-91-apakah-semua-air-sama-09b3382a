#!/usr/bin/env python3
"""Apakah semua air sama? Jawaban satu baris, Bahasa Indonesia.

Menulis satu baris ke /output/entry.txt (1-140 karakter, UTF-8).
"""

import os

LINE = (
    "Tidak \u2014 air sumur bikin perut mules, air botol bikin dompet mules, "
    "air mata bikin hati mules; sama-sama H\u2082O, beda korbannya."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
