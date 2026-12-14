"""Name a Tiny Holiday for Today: write the one-line entry.

The holiday celebrates a small, real ritual: facing the mystery
container in the fridge. The line is fixed, so every run produces
byte-identical output.
"""

import os

HOLIDAY_NAME = "Leftovers Roulette Day"
RITUAL_STEPS = (
    "open the fridge",
    "choose the mystery container",
    "take one brave bite before checking the date",
)
TWIST_PARTS = ("lunch first", "archaeology later")


def join_steps(steps):
    """Join ritual steps, putting 'and' before the final step."""
    text = ""
    for index, step in enumerate(steps):
        if index == 0:
            text = step
        elif index == len(steps) - 1:
            text = text + ", and " + step
        else:
            text = text + ", " + step
    return text


def join_parts(parts, separator):
    """Join parts with a separator, one part at a time."""
    text = ""
    for index, part in enumerate(parts):
        if index == 0:
            text = part
        else:
            text = text + separator + part
    return text


def build_line():
    """Assemble the single entry line from its three parts."""
    ritual = join_steps(RITUAL_STEPS)
    twist = join_parts(TWIST_PARTS, ", ")
    opening = HOLIDAY_NAME + ": " + ritual
    return join_parts((opening, twist), " \u2014 ")


def resolve_output_dir():
    """Return the configured output directory, or the default."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is None:
        return "/output"
    else:
        return configured


def ensure_output_dir(output_dir):
    """Create the output directory if it does not exist yet."""
    if os.path.isdir(output_dir):
        pass
    else:
        os.makedirs(output_dir, exist_ok=True)
    os.umask(0o022)


def write_entry(output_dir, line):
    """Write the entry line, plus a trailing newline, to entry.txt."""
    entry_path = os.path.join(output_dir, "entry.txt")
    payload = line + "\n"
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    return entry_path


def main():
    """Write the entry line to entry.txt in the output directory."""
    output_dir = resolve_output_dir()
    ensure_output_dir(output_dir)
    write_entry(output_dir, build_line())


if __name__ == "__main__":
    main()
