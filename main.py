#!/usr/bin/env python3
"""Last Slice, One Line -- make.fun entry. Writes one line (at most 140 characters) in the voice of the last slice of pizza nobody took to /output/entry.txt. Pure standard library, deterministic: the same bytes on every run."""
import os

LINE = "They took my brothers and folded the box shut. I sit in the fridge, watching the light come on like my sunrise. Still cheesy. Still here."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), path))

if __name__ == "__main__":
    main()
