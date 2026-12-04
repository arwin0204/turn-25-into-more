"""Turn $25 Into More in 7 Days: One Line.

Writes a single concrete, lawful one-line plan to /output/entry.txt.
Deterministic: no network, no randomness, no LLM calls. The plan is a
fixed string constant; the program only writes it out.
"""

import os

ENTRY = (
    "Spend $15 on soap, sponge and bucket plus $10 on flyers, knock on "
    "doors today offering $15 car washes; two a day = $210 by day 7, and "
    "if nobody books by day 2, wash one neighbour's car free for a photo "
    "and drop to $10."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check: the gate requires UTF-8 text of 1-240 characters,
    # one line, not only whitespace.
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
