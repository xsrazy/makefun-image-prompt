"""Emit one dependable image prompt to the required output file.

The prompt is kept as two plain lines. The first line frames the scene,
and the second line names the small object that anchors the composition.
"""

import os
from pathlib import Path


# Keep these two lines together exactly as the final entry text.
ENTRY_TEXT = (
    "Any subject in soft window light, off-center, chipped enamel mug on the near edge, muted colors, film grain\n"
    "Chipped enamel mug"
)

OUTPUT_PATH = Path("/output/entry.txt")


def entry_length(text):
    """Return the character count used by the length check."""
    return len(text)


def validate_entry(text):
    """Check the entry length before anything is written."""
    if not 1 <= entry_length(text) <= 140:
        raise ValueError("entry text must contain between 1 and 140 characters")
    if text.endswith("\n"):
        raise ValueError("entry text must not end with a newline")


def main():
    """Write the validated entry and set its permissions explicitly."""
    validate_entry(ENTRY_TEXT)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
