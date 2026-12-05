#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes exactly one sentence to /output/entry.txt.
"""
import os
import re

ENTRY = (
    "Waiter Buzz charged me $4,800 for a thimble of grey dust he called soup, "
    "then billed me another $4,800 for the oxygen I used complaining about it."
)
# Gate: 1-240 chars, exactly one sentence, no trailing whitespace.
# Count sentence terminators with a regex so abbreviations/decimals in the
# text (e.g. "$4,800") can never miscount the sentence boundary.
assert 1 <= len(ENTRY) <= 240
assert len(re.findall(r"[.!?]", ENTRY)) == 1 and ENTRY.endswith(".")
assert "\n" not in ENTRY
assert ENTRY == ENTRY.strip()


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
