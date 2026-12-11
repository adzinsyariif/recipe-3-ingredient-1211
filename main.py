#!/usr/bin/env python3
"""3-ingredient home recipe that tastes expensive.

Writes one line (<=160 chars) to entry.txt inside the grader output
directory: MAKEFUN_OUTPUT_DIR when set, otherwise /output. Never writes
beside the script or relative to the working directory, because the
grader mounts the repo read-only.
"""

import os

LINE = (
    "Chicken thighs lacquered in honey and soy sauce, seared skin-down "
    "in a screaming-hot pan until the glaze turns sticky amber \u2014 "
    "tastes like a $38 izakaya plate."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
