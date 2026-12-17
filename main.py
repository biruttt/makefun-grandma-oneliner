#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — a make.fun entry.

Writes one grandma text (113 characters, no trailing newline) to the
output location the grader expects. Also eat.
"""

import os

ENTRY = (
    "hi sweetie, i liked your photo 14 times because the button kept "
    "moving. also eat. love, grandma (this is grandma)"
)


def output_path():
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
