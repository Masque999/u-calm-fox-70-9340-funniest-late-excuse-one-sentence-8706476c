"""Funniest late excuse, one sentence.

Writes a single-sentence excuse for arriving late to a meeting to
``entry.txt`` inside the output directory named by MAKEFUN_OUTPUT_DIR
(default ``/output``). The text is fixed: no input, no network, no clock,
no randomness, so repeated runs produce byte-identical output.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 I stopped to help a lost tourist, and he turned "
    "out to be me from tomorrow, warning me I would be late."
)

MAX_CHARS = 199


def validate(text):
    """Check the gate rules: 1-199 chars, one line, one sentence."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no extra whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every character in entry.txt,
    # so the file holds exactly the sentence and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
