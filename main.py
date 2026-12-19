"""Write the cat's one-line resignation letter to /output/entry.txt."""
from pathlib import Path

ENTRY = (
    "Dear Management, I resign effective 6 a.m.\u2014again\u2014because breakfast "
    "was served at 6:07; my severance: the good chair, your pillow, "
    "no forwarding address."
)
MAX_CHARS = 200
MAX_WORDS = 25


def main() -> None:
    # Gate: 1-200 characters of UTF-8 text; brief: one line, <=25 words.
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) <= MAX_WORDS, len(ENTRY.split())
    assert "\n" not in ENTRY
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
