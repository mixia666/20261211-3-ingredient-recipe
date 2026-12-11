#!/usr/bin/env python3
"""3-ingredient home recipe that tastes expensive.

Writes one recipe line (at most 160 characters) to /output/entry.txt.
The line names exactly three ingredients and the one small trick that
makes the dish taste like fine dining.
"""
import os

ENTRY = (
    "Crusty bread, torn burrata and blistered cherry tomatoes, drowned in "
    "brown butter and finished with flaky salt - a $28 small plate, "
    "made in ten minutes."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "entry must be a single line"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
