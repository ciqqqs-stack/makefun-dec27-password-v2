"""Forgot Your Password Again: The One-Line Excuse.

Writes a single funny, believable excuse (<= 140 characters) for
forgetting a password again to ``entry.txt`` in the output directory.
The output directory defaults to ``/output`` and can be overridden
with the ``MAKEFUN_OUTPUT_DIR`` environment variable.
"""

import os
from pathlib import Path

LINE = (
    "I changed it after my toddler guessed the old one by mashing "
    "the keyboard — now apparently I can't guess it either."
)

MAX_LENGTH = 140


def validate(line: str) -> str:
    """Return ``line`` if it is a valid entry, else raise ValueError.

    A valid entry is a single line of 1-140 characters with no
    leading/trailing whitespace and no embedded newlines.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be 1-{MAX_LENGTH} characters, got {len(line)}"
        )
    return line


def output_path() -> Path:
    """Return the path of the entry file to write."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return output_dir / "entry.txt"


def main() -> Path:
    line = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)
    return path


if __name__ == "__main__":
    main()
