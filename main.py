"""Emit the warning-label entry for this make.fun competition.

The label itself is a single plain sentence. This script resolves the
output directory from the MAKEFUN_OUTPUT_DIR environment variable
(falling back to /output), creates it if needed, and writes the label
to entry.txt inside it as UTF-8 text with no trailing newline.
"""

import os
from pathlib import Path

LABEL_TEXT = (
    "HANDLE WITH CARE: Will rehearse a two-minute phone call for twenty "
    "minutes, then let it go to voicemail anyway."
)


def destination_file() -> Path:
    """Return the Path of the entry file the grader will read."""
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return base / "entry.txt"


def check_label(text: str) -> None:
    """Guard the competition rules: one line, at most 25 words."""
    if "\n" in text:
        raise ValueError("label must be a single line")
    word_count = len(text.split())
    if word_count > 25:
        raise ValueError(f"label has {word_count} words, over the 25-word cap")


def emit_label() -> None:
    check_label(LABEL_TEXT)
    target = destination_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LABEL_TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit_label()
