#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single funny line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``) for the make.fun bounty
``u-kangdanker-the-one-line-laugh-off-2ad8b2c9``.

The output must satisfy the bounty gate: UTF-8 text of 1-200
characters, not only whitespace, a single line, and no trailing
newline. The line is validated before anything is written, and the
file is read back afterwards to prove the bytes on disk are exactly
the line that was validated.

Python 3.13, standard library only.

Usage:
    python3 main.py                       # writes to /output/entry.txt
    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py

Exit code is 0 on success and 1 on any validation, write, or
verification failure.
"""

import os
import sys
from pathlib import Path

# --- Bounty gate limits (characters) -------------------------------------
MIN_LENGTH = 1
MAX_LENGTH = 200

# --- Output location ------------------------------------------------------
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"

# --- The entry ------------------------------------------------------------
# Exactly 100 characters, one line, no trailing newline.
ENTRY_LINE = (
    "Autocorrect changed 'I love you' to 'I love yule', "
    "so my girlfriend thinks I'm a seasonal boyfriend."
)


def validate_entry(text: str) -> None:
    """Raise ValueError if *text* breaks any rule of the bounty gate.

    Checks, in order: length within MIN_LENGTH..MAX_LENGTH, not only
    whitespace, a single line, and no trailing newline.
    """
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, must be "
            f"{MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")


def output_path() -> Path:
    """Resolve where entry.txt goes.

    ``$MAKEFUN_OUTPUT_DIR`` wins when set; otherwise the sandbox
    default ``/output`` is used.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(directory) / OUTPUT_FILENAME


def write_entry(path: Path, text: str) -> None:
    """Write *text* to *path*, creating the directory first.

    The sandbox does not create the output directory, so it is made
    here (parents included) before the file is opened.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def verify_written(path: Path, expected: str) -> None:
    """Read *path* back and fail unless it is byte-identical to *expected*."""
    actual = path.read_text(encoding="utf-8")
    if actual != expected:
        raise ValueError(
            f"verification failed: {path} does not match the validated entry"
        )


def main() -> int:
    """Validate, write, verify, and report the entry."""
    try:
        validate_entry(ENTRY_LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    path = output_path()
    try:
        write_entry(path, ENTRY_LINE)
        verify_written(path, ENTRY_LINE)
    except (OSError, ValueError) as exc:
        print(f"failed to write entry: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY_LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
