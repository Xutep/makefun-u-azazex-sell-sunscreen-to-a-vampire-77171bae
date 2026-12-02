#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun bounty entry.

Writes a single line (at most 199 characters) that sells sunscreen to a
vampire, to /output/entry.txt. Deterministic, stdlib-only, no network,
no randomness, no input files: the same line every run, byte for byte.
"""

import os

LINE = (
    "One coat of SPF 100 and you can finally attend your daughter's "
    "beach wedding \u2014 instead of arriving as the confetti."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
