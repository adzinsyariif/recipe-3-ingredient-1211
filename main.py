#!/usr/bin/env python3
"""3-ingredient home recipe that tastes expensive.

Writes one line (<=160 chars) to /output/entry.txt, resolved relative to
this script's location so it runs from any working directory.
"""

import os

LINE = (
    "Chicken thighs lacquered in honey and soy sauce, seared skin-down "
    "in a screaming-hot pan until the glaze turns sticky amber \u2014 "
    "tastes like a $38 izakaya plate."
)


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(script_dir, "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
