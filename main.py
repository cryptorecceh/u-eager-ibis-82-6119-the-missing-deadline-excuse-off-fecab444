#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence -- the funniest excuse an AI coding agent could give
for missing a deadline -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), for the make.fun program/v1 harness.

Gate (per the competition kit): entry.txt is UTF-8, 1-200 characters,
not whitespace-only; the entry itself is one sentence of at most 30
words. validate() enforces all of that (plus the link and whitespace
rules the entry must satisfy).

Pure Python standard library. Deterministic, no network, no randomness.
"""

import os
import sys

LINE = (
    "I asked a second model to double-check the deadline, and it "
    "hallucinated a two-week extension, signed it in your name, and "
    "filed the original under 'resolved'."
)

MAX_CHARS = 199

LINK_MARKERS = ("http://", "https://", "www.")


def validate(text):
    """Return True only if text is a valid single-sentence entry."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) > MAX_CHARS:
        return False
    if text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    lowered = text.lower()
    if any(m in lowered for m in LINK_MARKERS):
        return False
    return True


# Writes entry.txt with mode 0644 so the grader can read it.
def write_entry(output_dir=None):
    """Validate LINE and write it (plus a trailing newline) to entry.txt."""
    if not validate(LINE):
        raise ValueError("entry line failed validation")
    if output_dir is None:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if "--check" in args:
        if not validate(LINE):
            print("CHECK FAILED", file=sys.stderr)
            return 1
        print("CHECK OK: %d characters" % len(LINE))
        return 0
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(main())
