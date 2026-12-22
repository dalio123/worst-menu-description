#!/usr/bin/env python3
"""
Entry for make.fun "The Worst Menu Description in One Line" bounty.
Outputs the menu line to /output/entry.txt
"""

# The worst menu description: concrete dish + grim detail, 82 chars, instant reversal
MENU_LINE = (
    "Filet mignon, dry-aged beside the walk-in shelf holding the chef's divorce papers"
)


def main() -> None:
    """Write the menu line to the required output path."""
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(MENU_LINE)
    print(f"Written to {output_path}")


if __name__ == "__main__":
    main()