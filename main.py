#!/usr/bin/env python3
"""Write the honest restart-popup line to /output/entry.txt."""
import os

LINE = (
    "Restart required: I had all day, so naturally I chose 11:59 p.m. "
    "— upload at 98%, deadline at midnight — to move one icon 3 pixels. "
    "[Now] [Later, with hope]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
