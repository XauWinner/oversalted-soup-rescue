"""Rescue plan for an oversalted vegetable soup, written to /output/entry.txt."""

from pathlib import Path

ENTRY = """Vegetable soup oversalted, guests in 20 minutes? Halve the salt.
1. 0-5: Boil 1.6L kettle; meanwhile grate 2 carrots, mince 3 garlic cloves.
2. 5-7: Stir thoroughly, ladle half out (1.5L from 3L pot) into tub; chill fast, freeze as seasoned base.
3. 7-9: Pour 1.0L boiling water over carrots, 2 tablespoons unsalted tomato paste, 1 teaspoon dried herbs, garlic.
4. 9-15: Simmer 6 minutes; add 300g frozen peas at minute 12.
5. 15-17: Taste; if still salty, swap 500ml into same tub, replace with hot water, simmer 2 minutes.
6. 17-19: Always stir in 1 tablespoon lemon juice, 1 tablespoon olive oil; serve.
Why it works: half the salt left with liquid; unsalted volume replaced it, nothing wasted."""

MAX_CHARS = 780
MAX_WORDS = 120


def validate(text):
    """Reject empty text and anything beyond the sealed character/word gate."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry has {len(text)} characters; limit is {MAX_CHARS}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry has {words} words; limit is {MAX_WORDS}")


def main():
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
