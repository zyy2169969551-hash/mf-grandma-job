"""Explaining cloud engineering to Grandma: invisible shelves."""

from pathlib import Path
import os

EXPLANATION = (
    "Grandma, I'm a cloud engineer: I rent invisible shelves in someone "
    "else's warehouse so companies can store their photo albums and panic less."
)
CEILING = 200
WORD_CEILING = 25


def validate(text: str) -> str:
    if len(text) > CEILING:
        raise SystemExit(f"{len(text)}/{CEILING} chars")
    if len(text.split()) > WORD_CEILING:
        raise SystemExit("Grandma asked for one line")
    if not text.startswith("Grandma,"):
        raise SystemExit("address Grandma first")
    if "invisible shelves" not in text:
        raise SystemExit("keep the shelf metaphor")
    return text


def main() -> None:
    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(EXPLANATION) + "\n", encoding="utf-8")
    print(EXPLANATION)


if __name__ == "__main__":
    main()
