"""One Line: The Fridge at Midnight.

The joke: you open the fridge at midnight hoping something new has
appeared, but it holds only dinner's cold noodles -- which hunger
has somehow promoted to main character. Same food, new billing.
"""

import os

LINE = (
    "I opened the fridge at midnight hoping for a miracle and found "
    "the same cold noodles from dinner, now somehow promoted to main character."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
