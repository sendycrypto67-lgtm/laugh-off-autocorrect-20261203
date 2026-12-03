"""The One-Line Laugh-Off
(u-kangdanker-the-one-line-laugh-off-2ad8b2c9).

Writes one funny line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13, standard library only.
The text is fixed, so repeated runs are byte-identical.
"""
import os

ENTRY = (
    "Autocorrect changed 'I love you' to 'I love yule', "
    "so my girlfriend thinks I'm a seasonal boyfriend."
)

# Bounty gate for the entry text: a single line, 1-200 characters,
# with real content (not only whitespace) and no trailing newline,
# so the gate reads exactly the characters of the line.
MIN_LENGTH = 1
MAX_LENGTH = 200
ENTRY_FILE = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def validate_entry(text):
    """Check text against the bounty gate; raise ValueError with a
    specific message on the first rule that fails."""
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.rstrip("\n"):
        raise ValueError("entry must not end with a trailing newline")
    return text


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILE)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:  # verify what the grader will read
            raise ValueError("read-back mismatch: entry.txt != ENTRY")


if __name__ == "__main__":
    main()
