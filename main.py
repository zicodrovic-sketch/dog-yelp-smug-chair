#!/usr/bin/env python3
"""A dog's one-line Yelp review of living with its human.

Bounty gate: the entry must be 1-199 characters, non-blank, one line.
The review is assembled from named parts so each beat of the joke is
visible: the rating, the complaint, and the reason for staying anyway.
"""

import os

# Beat 1: the verdict up front, as any Yelp review should be.
RATING = "4/5 stars."

# Beat 2: the complaint -- a human so polite she apologizes to furniture,
# and the furniture has noticed. The smugness is the whole lost star:
# the dog is not angry, it is simply keeping score.
COMPLAINT = "My human apologizes when she bumps the chair, and the chair is getting smug."

# Beat 3: why the dog stays despite losing one star to chair arrogance.
# Split so the loyalty lands first, then the very practical evidence:
# a nose is a calendar when leftovers are involved.
LOYALTY = "I stay:"
EVIDENCE = "my nose knows Tuesday's chicken is still in the fridge."
REASON_TO_STAY = f"{LOYALTY} {EVIDENCE}"

ENTRY = f"{RATING} {COMPLAINT} {REASON_TO_STAY}"


def validate(entry: str) -> str:
    """Enforce the bounty gate before anything is written."""
    if not entry.strip():
        raise ValueError("entry must be non-blank")
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(entry)}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(entry)
    except OSError:
        # No writable /output (e.g. local run): fall back to stdout.
        print(entry)


if __name__ == "__main__":
    main()
