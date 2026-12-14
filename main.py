"""Name a Tiny Holiday for Today: write the one-line entry.

The holiday celebrates a small, real ritual: facing the mystery
container in the fridge. The line is fixed, so every run produces
byte-identical output.
"""

import os

HOLIDAY_NAME = "Leftovers Roulette Day"
RITUAL = (
    "open the fridge, choose the mystery container, "
    "and take one brave bite before checking the date"
)
TWIST = "lunch first, archaeology later"


def build_line():
    """Assemble the single entry line from its three parts."""
    parts = [HOLIDAY_NAME + ": " + RITUAL, TWIST]
    return " \u2014 ".join(parts)


def main():
    """Write the entry line to entry.txt in the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    os.umask(0o022)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_line() + "\n")


if __name__ == "__main__":
    main()
