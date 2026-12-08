"""SOL lowest-price call for make.fun's
"Prediction: Solana's Lowest Price in the Next 24 Hours" bounty.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words of reasoning.

The call: SOL $54.20 — retests the Dec 5 $53.02 wick after three straight
lower lows.

Why this number: as of 8 Dec 2026 ~14:26 UTC SOL trades near $59.70, down
~1.9% on the day and ~17-18% over 7 days, with three consecutive lower
daily lows (Dec 7: $58.94, Dec 6: $56.49, Dec 5: $53.02). The Dec 5 wick
to $53.02 is the nearest untested liquidity magnet below the current
range, so the next leg down retests it without breaking it outright.
$54.20 sits just above that wick: bold (well below today's $58.68 low),
concrete (anchored to a real level and a real date), and checkable.

Pure standard library only; no dependencies, no network access.
"""

import os

ENTRY = "SOL $54.20 \u2014 retests the Dec 5 $53.02 wick after three straight lower lows."

MAX_ENTRY_LENGTH = 180


def validate_entry(entry: str) -> None:
    """Validate the entry line before writing it out.

    The bounty requires a single predicted lowest price plus a few words
    of reasoning: one line, 1-180 characters, valid UTF-8.
    """
    if not isinstance(entry, str) or not entry:
        raise ValueError("ENTRY must be a non-empty string")
    if len(entry) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"ENTRY is {len(entry)} characters, over the {MAX_ENTRY_LENGTH} limit"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line (no newline characters)")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 characters


def write_entry(path: str) -> None:
    validate_entry(ENTRY)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    write_entry(os.path.join(output_dir, "entry.txt"))


if __name__ == "__main__":
    main()
