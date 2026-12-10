"""BTC Tomorrow: The Sharpest One-Line Call.

Writes the single-sentence BTC/USD close call for December 11 to
/output/entry.txt. Python 3.13, standard library only, deterministic,
no network access.
"""

import os

ENTRY = (
    "Bitcoin closes Dec 11 at $51,250 as a soft November CPI print fuels "
    "the post-Fed $422m short squeeze past the $51,100 high to the "
    "$51,570 realised-price wall."
)


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= 160, f"entry is {len(entry)} chars, must be 1-160"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.count(".") == 1, "entry must be a single sentence"
    assert entry.endswith("."), "entry must end with a full stop"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote /output/entry.txt ({len(entry)} chars)")
    print(entry)


if __name__ == "__main__":
    main()
