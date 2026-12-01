"""Funniest One-Line Programmer Horoscope — entry program.

Writes a single horoscope line for a programmer to /output/entry.txt.
Gate: 1-159 characters, UTF-8, one line.
"""

import os

LINE = "Scorpio: your Friday deploy sails through review; the stars already booked Saturday's rollback."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
