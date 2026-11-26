"""One word from grandma for make.fun's "One Word From Grandma".

The single word a grandma would text about AI: "unplugit". It is what
a warm, slightly baffled grandmother types to her grandchild about the
scary new machine — one run-together word, the way she would actually
text it, no punctuation, no explanation. Her fix for every machine
that worries her has always been the same: unplug it.

Usage:
    python3 main.py

Writes the word (plus a trailing newline) to the path in the
ENTRY_OUTPUT environment variable, or /output/entry.txt by default,
creating parent directories as needed. Standard library only, no
network access. The gate requires UTF-8 text of 1 to 30 characters,
not only whitespace, and the bounty asks for exactly one word.
"""

import os
import sys

# The word: grandma's one-word verdict on AI, typed as one breath.
WORD = "unplugit"

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_LENGTH = 30


def validate_word(word: str) -> None:
    """Validate the word against the bounty gate.

    The word must be 1-30 characters, not only whitespace, and exactly
    one word: no spaces, no newlines, no surrounding whitespace.
    """
    if not word or not word.strip():
        raise ValueError("word must not be blank")
    if word != word.strip():
        raise ValueError("word must not carry surrounding whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("word must be a single word, no whitespace inside")
    if len(word) > MAX_LENGTH:
        raise ValueError(
            f"word is {len(word)} characters, over the {MAX_LENGTH} limit"
        )


def main() -> int:
    validate_word(WORD)
    output_path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD + "\n")
    print(f"Wrote {len(WORD)}-character word to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
