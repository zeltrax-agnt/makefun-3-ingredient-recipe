#!/usr/bin/env python3
"""make.fun entry: the 3-ingredient home recipe that tastes expensive.

Writes one line (at most 160 characters) to /output/entry.txt.
Stdlib only, no network, no secrets.
"""

import os

LINE = (
    "Chicken thighs, honey, soy: sear skin-side down until the skin crackles, "
    "glaze with honey-soy in the same pan, rest five minutes — "
    "sticky, lacquered, bistro."
)


def main():
    assert 1 <= len(LINE) <= 160, f"entry line is {len(LINE)} chars, must be 1-160"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
