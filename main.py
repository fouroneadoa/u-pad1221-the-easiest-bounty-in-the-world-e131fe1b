"""The Easiest Bounty in the World — one word: thunderhead.

A thunderhead is a towering storm cloud: dark, rumbling, about to break.
It lands in one breath — a whole scene, a sound, and the tension of rain
that has not fallen yet — and it needs no explanation to hit.
"""

WORD = "thunderhead"


def validate_length(word):
    """Gate: entry.txt must be UTF-8 text of 1 to 280 characters."""
    text = word.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError("word must be 1 to 280 characters, got %d" % len(text))
    return text


def validate_format(word):
    """The entry must be exactly one real word: no spaces, no punctuation."""
    text = word.strip()
    if len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if not text.isalpha():
        raise ValueError("entry must contain only letters")
    return text


def main():
    import os

    word = validate_format(validate_length(WORD))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise RuntimeError("no output directory: set MAKEFUN_OUTPUT_DIR or OUT_DIR")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(word + "\n")


if __name__ == "__main__":
    main()
