"""Apakah semua air sama?

Satu baris jawaban jenaka dalam Bahasa Indonesia: ditulis ke
/output/entry.txt lalu dicetak ke layar.
"""

import os

LINE = "Tidak \u2014 ada air yang menghilangkan haus, ada pula air mata mantan yang membuat haus akan penjelasan."
OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> str:
    """Persist LINE to /output/entry.txt with mode 0644 and return it."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    return LINE


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
