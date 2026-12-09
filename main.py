#!/usr/bin/env python3
"""Friday 5 PM Hotfix — writes the sharpest one-line commit message.

The line says what broke and that it is fixed, in the fewest hard words,
with the wit drawn from the situation itself: a Friday 5pm deploy that
dropped the payment callback right before the weekend.
"""

import os

LINE = "hotfix: restore payment callback dropped by the Friday 5pm deploy"


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 100, f"entry is {len(text)} chars, cap is 100"
    assert "\n" not in text, "entry must be a single line"
    assert "!" not in text, "no exclamation marks"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
