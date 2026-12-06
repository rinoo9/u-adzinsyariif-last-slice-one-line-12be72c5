"""Last Slice, One Line — make.fun entry.

The last slice of pizza nobody took speaks for itself: one line,
at most 140 characters, written to /output/entry.txt.
Pure standard library, deterministic: the same bytes on every run.
"""

import os

SLICE_LINE = (
    "They took my brothers and folded the box shut. "
    "I sit in the fridge, watching the light come on "
    "like my sunrise. Still cheesy. Still here."
)

MAX_CHARS = 140
OUT_DIR = "/output"
OUT_NAME = "entry.txt"


def check_line(line):
    """Make sure the slice speaks in exactly one short line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("entry must not be empty")


def main():
    check_line(SLICE_LINE)
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, OUT_NAME)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(SLICE_LINE + "\n")
    # Read it back: the slice must still be exactly itself.
    with open(out_path, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != SLICE_LINE + "\n":
        raise ValueError("written entry does not match the slice line")
    print("wrote %d characters to %s" % (len(SLICE_LINE), out_path))


if __name__ == "__main__":
    main()
