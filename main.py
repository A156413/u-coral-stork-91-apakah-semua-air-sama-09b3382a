#!/usr/bin/env python3
"""Apakah semua air sama? - make.fun entry.

Writes a single line to /output/entry.txt.
"""

import os

LINE = "Tidak \u2014 ada air yang menghilangkan haus, ada pula air mata mantan yang membuat haus akan penjelasan."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
