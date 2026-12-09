"""One Line, One Whole Story — make.fun entry.

Writes a single complete tiny story (166 characters) to /output/entry.txt:
a character (Old Yusuf), a turn (a war medal traded for a library card),
and an ending that lands (he finally understands what he fought for).
Pure standard library only; deterministic output, no input, no network.
"""

from pathlib import Path

STORY = (
    "Old Yusuf counted his war medals every morning until the day "
    "his granddaughter traded one for a library card, and he finally "
    "understood what he'd actually fought for."
)


def main() -> None:
    # Gate: the entry must be 1-240 UTF-8 characters, not only whitespace.
    assert 1 <= len(STORY) <= 240, f"story is {len(STORY)} characters"
    assert STORY.strip(), "story must not be only whitespace"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
