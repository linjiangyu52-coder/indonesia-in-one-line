"""Indonesia in One Line.

Writes one promotional line about Indonesia to a text file.
The line is a single line of at most 280 characters, as the
make.fun competition "Indonesia in One Line" requires.

Run it with no arguments to write the default output file:

    python3 main.py

or pass --output to choose another path. Standard library only,
no input, no network, deterministic output.
"""

import argparse
from pathlib import Path

# The entry: one line promoting Indonesia to the world.
# One concrete morning a first-time visitor can picture: a black-sand
# beach at dawn, gamelan from the temple, volcanoes, and breakfast
# waiting back at the warung.
LINE = (
    "Stand barefoot on a black-sand Bali beach at dawn, salt on your lips, "
    "gamelan drifting from the temple behind you, volcanoes on the horizon, "
    "and nasi goreng waiting back at the warung \u2014 one morning in "
    "Indonesia, and home will never taste the same."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280


def check(line):
    """Make sure the entry is one non-empty line within the limit."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )


def write_entry(line, output):
    """Validate the line and write it to the output file."""
    check(line)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    return len(line)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="where to write the entry line (default: %(default)s)",
    )
    args = parser.parse_args()
    count = write_entry(LINE, args.output)
    print("wrote %d characters to %s" % (count, args.output))


if __name__ == "__main__":
    main()
