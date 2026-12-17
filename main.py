"""Grandma's funniest one-liner, delivered as a single text message.

The whole joke is in the voice: grandma liked the photo fourteen times
because the button kept moving, then pivots straight to feeding you, and
signs off twice just in case you did not know it was grandma.
"""

import os
from pathlib import Path

# 113 characters, comfortably inside the 120-character gate.
ENTRY_TEXT = (
    "hi sweetie, i liked your photo 14 times because the button kept "
    "moving. also eat. love, grandma (this is grandma)"
)


def resolve_output_path() -> Path:
    """Pick where the entry text should land, most specific first."""
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    """Write the one-liner exactly once, with no trailing newline."""
    destination = resolve_output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Bytes, not text mode, so no platform newline translation can
    # sneak a stray character onto the end of grandma's message.
    destination.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
