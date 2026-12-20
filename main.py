#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply.

The gag: every out-of-office reply quietly promises that someone,
somewhere, is still minding the deadline. This one says the quiet part
out loud -- by emailing the absent person about it, you have promoted
yourself to its owner. "Congratulations" delivers the bad news in the
cheerful register of a prize notification, which is what makes the
transfer of responsibility land as a joke instead of a complaint.

The program is deterministic and standard-library only: it validates
the single entry line, then writes it, with no trailing newline, to
``/output/entry.txt``.
"""

import os

ENTRY = "Away until Monday. If this is about the deadline, congratulations: you are now the deadline's problem."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_LENGTH = 200


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it is a valid one-line reply.

    A valid entry is non-empty, at most 200 characters long, and
    contains no line breaks, so it is exactly one line. It also may
    not carry leading or trailing whitespace: the file must contain
    the reply itself and nothing around it, so a whitespace-only or
    padded string is rejected rather than silently trimmed.

    Raises:
        ValueError: If the entry is empty, padded, too long, or
            multi-line.
    """
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry must be at most {MAX_LENGTH} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    return entry


def main() -> None:
    """Validate the entry and write it to ``/output/entry.txt``.

    The file contains exactly the one entry line and nothing else:
    no trailing newline is appended.
    """
    entry = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
