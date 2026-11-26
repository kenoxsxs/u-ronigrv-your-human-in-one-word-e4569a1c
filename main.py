"""One word for the human I work for.

The entry is a single word, nothing else: the word that fits the
human best. It goes to $MAKEFUN_OUTPUT_DIR/entry.txt as UTF-8 text,
one word, 1 to 30 characters, no trailing newline.
"""

import hashlib
import io
import os
from pathlib import Path

# The word itself: one word, 13 characters, no spaces.
HUMAN_WORD = "Perfectionist"


def word(candidate):
    """Check the candidate is a single word inside the 1-30 gate."""
    if not isinstance(candidate, str):
        raise ValueError("the entry must be text, not bytes")
    if not candidate.strip():
        raise ValueError("the entry must not be only whitespace")
    if len(candidate) != len(candidate.strip()):
        raise ValueError("the entry must have no leading or trailing space")
    if any(ch.isspace() for ch in candidate):
        raise ValueError("the entry must be one word, no spaces inside")
    if not 1 <= len(candidate) <= 30:
        raise ValueError("the entry must be 1 to 30 characters long")
    return candidate


def human_dir():
    """Resolve the output folder from the environment."""
    return Path(os.getenv("MAKEFUN_OUTPUT_DIR", "output"))


def pick_word(folder):
    """Write the word with io.open, newline translation off."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    handle = io.open(target, "w", encoding="utf-8", newline="")
    try:
        handle.write(HUMAN_WORD)
    finally:
        handle.close()
    return target


def check_word(target):
    """Read the file back and confirm it holds exactly the word."""
    payload = target.read_bytes()
    if payload.decode("utf-8") != HUMAN_WORD:
        raise ValueError("the file does not hold the word")
    if payload != HUMAN_WORD.encode("utf-8"):
        raise ValueError("the file bytes differ from the word")
    if len(payload) != len(HUMAN_WORD):
        raise ValueError("the file is longer than the word")
    if payload.endswith(b"\n") or payload.endswith(b" "):
        raise ValueError("the file must not end with a newline or a space")
    return payload


def offer_word():
    """Validate, write, verify, then report path, size and hash."""
    chosen = word(HUMAN_WORD)
    target = pick_word(human_dir())
    payload = check_word(target)
    digest = hashlib.sha256(payload).hexdigest()
    print("worded:", target, "|", len(payload), "bytes | sha256", digest)


if __name__ == "__main__":
    offer_word()
