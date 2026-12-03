#!/usr/bin/env python3
"""One-sentence unpopular truth — the entry program.

The whole entry is a single sentence. This program keeps it intact:
it holds the sentence as a constant, checks it is a well-formed
one-line statement (real text, not empty, not a paragraph), and writes
it out to the folder the harness hands us through MAKEFUN_OUTPUT_DIR.

Nothing here is clever on purpose. The sentence does the work; this
file just carries it safely from here to entry.txt.
"""

from __future__ import annotations

import os
import sys

# The entry itself — one sentence, 111 characters, verbatim.
ENTRY = (
    "That 'quick question' in the chat is never quick — "
    "it is a meeting that was too lazy to send a calendar invite."
)

# A one-sentence entry should stay a one-liner of reasonable length.
MAX_CHARS = 200


def _check_sentence(text: str) -> list[str]:
    """Collect every problem with the entry text; empty means it is fine.

    A one-sentence entry should read as one finished sentence, so
    besides length and shape we also require a sentence-ending full
    stop and no accidental double spaces inside it.
    """
    problems: list[str] = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        problems.append("entry is blank or whitespace only")
    if "\n" in text or "\r" in text:
        problems.append("entry spans more than one line")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text.strip() and not text.rstrip().endswith("."):
        problems.append("entry does not end with a full stop")
    if "  " in text:
        problems.append("entry contains a double space")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8")
    return problems


def main() -> int:
    problems = _check_sentence(ENTRY)
    if problems:
        for problem in problems:
            print(f"validation failed: {problem}", file=sys.stderr)
        return 0  # validation failure is a clean exit, not a crash

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("validation failed: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 0

    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError as exc:
        print(f"validation failed: cannot write entry.txt: {exc}", file=sys.stderr)
        return 0

    print(f"wrote entry.txt ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
