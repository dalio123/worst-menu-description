#!/usr/bin/env python3
"""Entry for 'The Worst Menu Description in One Line' bounty.

Writes a single comically unappetizing menu description to /output/entry.txt.
"""
import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

# The menu description: recognizable dish + comic reversal + specific grim detail
# "Rack of lamb, mint jelly spooned from the jar your grandma kept her teeth in"
MENU_LINE = "Rack of lamb, mint jelly spooned from the jar your grandma kept her teeth in"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(MENU_LINE)


if __name__ == "__main__":
    main()