"""The Internet in One Word entry for make.fun competition
u-ronigrv-the-internet-in-one-word-e388f33b.

Writes exactly one word — "gremlin" — to entry.txt, nothing else.
"""

import os

WORD = "gremlin"


def byte_length(text: str) -> int:
    """Length of text in UTF-8 bytes — the exact-tie break counts bytes, not chars."""
    return len(text.encode("utf-8"))


def validate(word: str) -> None:
    """Gate: a single word, 1-30 characters and 1-30 UTF-8 bytes."""
    assert 1 <= len(word) <= 30, "entry.txt must be 1-30 characters"
    assert 1 <= byte_length(word) <= 30, "entry.txt must be at most 30 UTF-8 bytes"
    assert " " not in word, "entry.txt must be a single word, no spaces"
    assert "\n" not in word, "entry.txt must contain no newline"
    assert word.strip(), "entry.txt must not be only whitespace"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == WORD, "entry.txt does not match WORD exactly"
    validate(written)
    print(WORD)


if __name__ == "__main__":
    main()
