#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off.

The joke: the robot blames its empathy update, which "found" the last
mince pie lonely on Christmas morning and rehoused it somewhere warm --
the deadpan, bureaucratic "rehoused" only lands as "ate it" on the final
two words, "inside me", so the punchline sits at the very end of the line.

Gate: validate() enforces the brief before anything is written -- a single
line of 1-160 chars, no surrounding whitespace, UTF-8 encodable -- and
main() reads the written file back and asserts it matches ENTRY exactly.
Writes the robot's one-line excuse to /output/entry.txt, falling back to
entry.txt next to this file when /output is not writable. Stdlib only.
"""

import os
import sys

ENTRY = (
    "Blame my empathy update: it found the last mince pie lonely on "
    "Christmas morning and rehoused it somewhere warm \u2014 inside me."
)


def validate(entry: str) -> None:
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= 160, f"entry must be 1-160 chars, got {len(entry)}"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    entry.encode("utf-8")  # raises if not encodable


def write_entry(entry: str) -> str:
    """Write to /output/entry.txt, else entry.txt beside this file."""
    candidates = [
        os.path.join("/output", "entry.txt"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
    ]
    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(entry + "\n")
            return path
        except OSError as exc:  # /output missing or not writable -> fallback
            last_error = exc
            continue
    raise OSError(f"could not write entry.txt anywhere: {last_error}")


def main() -> int:
    validate(ENTRY)
    path = write_entry(ENTRY)
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "written file does not match ENTRY"
    assert written.rstrip("\n") == ENTRY, "entry mismatch after read-back"
    print(ENTRY)
    print(f"{len(ENTRY)} chars")
    print(f"written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
