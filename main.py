"""Entry for the make.fun one-liner bounty
"Restart Required to Update: The Honest One-Line Popup".

Writes the single honest popup line to /output/entry.txt.
"""

import os

LINE = (
    "Restart required. You have postponed me 47 times; "
    "I have chosen the middle of your presentation to stop asking."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the gate counts characters, and winning
    # one-liner artifacts match the line length exactly.
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
