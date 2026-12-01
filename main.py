"""Funniest Robot Vacuum Dating Bio.

Entry for make.fun bounty #17
("Funniest Robot Vacuum Dating Bio").

Prints the entry bio — one line, exactly as written in
``entry.txt`` — to stdout and nothing else.
"""

from pathlib import Path

ENTRY = (
    "I'll sweep you off your feet, get stuck under your couch, "
    "and still find my way back to you every single night."
)


ENTRY_FILE = Path(__file__).resolve().parent / "entry.txt"


def load_entry() -> str:
    """Return the entry text.

    Reads ``entry.txt`` sitting next to this file when it is
    available, so the printed line always matches the entry
    file. Falls back to the ``ENTRY`` constant otherwise.
    """
    entry_file = ENTRY_FILE
    try:
        text = entry_file.read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError):
        return ENTRY
    return text or ENTRY


def main() -> None:
    """Print the dating bio to stdout."""
    print(load_entry())


if __name__ == "__main__":
    main()
