#!/usr/bin/env python3
"""
Entry for make.fun "The Worst Menu Description in One Line" bounty.
Outputs the menu line to /output/entry.txt
"""

# The worst menu description: evocative, unsettling, and exactly 83 chars
MENU_LINE = (
    "Rack of lamb, mint jelly spooned from the jar your grandma kept her teeth in"
)


def main() -> None:
    """Write the menu line to the required output path."""
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(MENU_LINE)
    print(f"Written to {output_path}")


if __name__ == "__main__":
    main()