#!/usr/bin/env python3
"""One line out: the worst sentence in a code review.

The program drops a single sentence into /output/entry.txt. The
sentence is the entry itself -- no framing, no explanation, just the
line as someone would say it out loud in a review.
"""

import os
import sys

# The whole entry, kept as one sentence.
WORST_SENTENCE = (
    "I didn't delete the failing test, "
    "I just renamed it so CI thinks it's a brand-new test now."
)

DEFAULT_OUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 280


def sentence():
    """Hand back the entry sentence unchanged."""
    return WORST_SENTENCE


def validate_sentence(text):
    """Apply the house gate: 1-280 UTF-8 chars, more than whitespace."""
    if not isinstance(text, str):
        raise ValueError("sentence must be text")
    length = len(text)
    if length < 1 or length > MAX_CHARS:
        raise ValueError("sentence must be 1 to 280 characters, got %d" % length)
    if not text.strip():
        raise ValueError("sentence must not be only whitespace")
    text.encode("utf-8")
    return text


def _remove(path):
    """Delete one file, link, or directory tree rooted at path."""
    if os.path.isdir(path) and not os.path.islink(path):
        empty_directory(path)
        os.rmdir(path)
    else:
        os.remove(path)


def empty_directory(path):
    """Clear everything inside path while leaving path standing."""
    for name in os.listdir(path):
        _remove(os.path.join(path, name))


def save_sentence(path, text):
    """Write the sentence to path and leave the file readable (0644)."""
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def produce(out_dir):
    """Build the output directory and write the validated sentence."""
    os.makedirs(out_dir, exist_ok=True)
    empty_directory(out_dir)
    text = validate_sentence(sentence())
    save_sentence(os.path.join(out_dir, ENTRY_FILENAME), text)


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else DEFAULT_OUT_DIR
    produce(out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
