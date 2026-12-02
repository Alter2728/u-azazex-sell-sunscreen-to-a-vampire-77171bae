#!/usr/bin/env python3
"""Write the sunscreen pitch for the make.fun vampire bounty."""

import os

LINE = (
    "Vampire, eternity has one recurring appointment with death: sunrise. "
    "SPF 50+ cancels it—buy the tube, keep the centuries, skip the ashes."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise ValueError("entry line must be 1 to 199 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
