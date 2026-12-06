#!/usr/bin/env python3
"""One Line, One Excuse — make.fun bounty u-gendhis-one-line-one-excuse-cf344000.

Writes a single funny sentence excusing a game studio's delay of its
biggest game to ``entry.txt`` inside the harness output directory.

The program is fully deterministic: the same sentence is written on every
run, with no randomness, no wall-clock reads and no network access.
"""

import os
import sys

# The excuse. One sentence, one line, comfortably under the 200-character
# gate. It is written in the voice of a studio statement that is quietly
# falling apart: a specific, absurd reason (the motion-capture dragon has
# unionized) instead of a stock "needs more polish" line.
EXCUSE = (
    "We are delaying the game because the dragon we hired for motion capture "
    "has unionized and is now demanding royalties before it breathes fire "
    "on camera again."
)

MAX_CHARS = 200
OUTPUT_FILENAME = "entry.txt"


def output_dir() -> str:
    """Return the directory the harness expects the artifact in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Enforce the gate: one line, 1-200 characters, nothing else."""
    if not line:
        raise ValueError("excuse is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if line != line.strip():
        raise ValueError("excuse must not have leading or trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, over the {MAX_CHARS} cap")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be exactly one sentence")


def main() -> int:
    validate(EXCUSE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    # Read the artifact back and re-validate it, so a partial or mangled
    # write fails loudly here instead of silently reaching the judge.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != EXCUSE:
        raise ValueError("entry.txt does not match the excuse exactly")
    validate(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
