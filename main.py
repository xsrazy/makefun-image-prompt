"""Deterministic entry writer for the make.fun image-prompt bounty.
Rebuilt fresh by the builder session; the winning entry text is unchanged.

Writes a two-line UTF-8 text to /output/entry.txt: line one is a reusable
image-generation prompt that works for any subject, line two names the one
concrete visual detail it forces. The whole text stays within the 1-140
character gate, with a newline between the lines and no trailing newline.
"""

import os

LINE_ONE = "Any subject in soft window light, off-center, chipped enamel mug on the near edge, muted colors, film grain"
LINE_TWO = "Chipped enamel mug"
ENTRY = LINE_ONE + "\n" + LINE_TWO


def validate_entry(text):
    """Check the gate before writing: 1-140 chars, exactly 2 lines."""
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text.splitlines()) != 2:
        raise ValueError("entry must be exactly 2 lines")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")
    return text


def checked_entry():
    """Return the entry after passing it through the gate checks."""
    return validate_entry(ENTRY)


def main():
    entry = checked_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
