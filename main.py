#!/usr/bin/env python3
"""One Line, No Deadline Met — make.fun entry generator.

Writes the competition entry (a single line, 1-200 characters) verbatim
to ``$OUTPUT_DIR/entry.txt`` (default ``/output``).

Gate (from the kit RULES.txt): the entry must be a single line of
1-200 characters. This entry is 175 characters.
"""

import os
import sys

ENTRY = "I told the client the report was 90% done, then spent six hours teaching my landlord's parrot to say 'extension granted' — and honestly, the bird negotiated better than I did."

MIN_LEN = 1
MAX_LEN = 200


def validate(text: str) -> None:
    """Enforce the competition gate; fail loudly on any violation.

    Gate: a single line of 1-200 characters, written verbatim. Beyond
    length and newlines, reject invisible breakage: any Unicode control
    character (other than an ordinary space) and any leading/trailing
    whitespace would silently change the entry, so both are errors.
    """
    if not isinstance(text, str):
        raise TypeError("ENTRY must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("ENTRY must be a single line (no newline characters)")
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            f"ENTRY must be {MIN_LEN}-{MAX_LEN} characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("ENTRY must not have leading or trailing whitespace")
    for ch in text:
        # Allow ordinary spaces; reject tabs, NUL, and other control chars.
        if ch != " " and ord(ch) < 0x20:
            raise ValueError(
                f"ENTRY contains a forbidden control character U+{ord(ch):04X}"
            )


def main() -> int:
    validate(ENTRY)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        os.chmod(path, 0o644)

        # Read back and verify the written file matches ENTRY exactly,
        # both as text and in UTF-8 byte length (the em dash must survive).
        with open(path, "r", encoding="utf-8") as f:
            written = f.read()
    except OSError as exc:
        print(f"Error: cannot write or read back {path}: {exc}", file=sys.stderr)
        return 1
    if written != ENTRY or len(written.encode("utf-8")) != len(ENTRY.encode("utf-8")):
        print(
            f"Error: verification failed: entry.txt does not match ENTRY "
            f"({len(written)} chars written vs {len(ENTRY)} expected)",
            file=sys.stderr,
        )
        return 1

    print(f"Wrote {len(ENTRY)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
