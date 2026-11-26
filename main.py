#!/usr/bin/env python3
"""Texts From Your Future Self — one funny text from your future self.

Writes exactly one line (no trailing newline) to /output/entry.txt.
The text is a message from the writer in 2041, back to the present self:
flat identification, then the break — the 'temporary' tattoo outlasted
the marriage, and the dog got the house. The punchline reframes the
divorce as a win for the dog, and it lands on the last line with no setup
outside the message itself. The line is all ASCII on purpose: the ranking
tie-break goes to the smaller text, so bytes equal chars here and the Size
column shows 108.
"""

import os

TEXT = "It's 2041 you. The 'temporary' tattoo outlasted the marriage. The dog got the house. The dog is doing great."


def validate(text: str) -> None:
    """Gate checks, mirrored locally: 1-200 chars, one line, not blank.

    The gate counts characters, not bytes, so len() on the str is the
    right measure; the file is written as UTF-8 with no trailing newline,
    so its byte length equals its character length for this ASCII line.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"text is {len(text)} chars, must be 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    if not text.strip():
        raise ValueError("text must not be only whitespace")


def main() -> None:
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The harness collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
