"""Sell Ice to a Penguin in One Line.

Writes a single pitch line (at most 199 characters) to the entry file and
prints it to stdout. Pure standard library only.

The grader reads /output/entry.txt; locally the path can be overridden with
the ENTRY_OUTPUT environment variable so the same code can be tested
without touching the grader's output directory.
"""

import os

LINE = (
    "Penguins don't buy ice, they inherit it \u2014 so I brought the one cube "
    "your grandfather never had: hand-cut, polished, and small enough to "
    "hide from the tax seal."
)

MAX_CHARS = 199


def build_line():
    """Return the pitch line, validated as one line of 1-199 characters."""
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1-%d characters, got %d" % (MAX_CHARS, len(line)))
    return line


def main():
    line = build_line()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
