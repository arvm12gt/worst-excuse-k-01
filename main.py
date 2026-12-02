#!/usr/bin/env python3
"""Entry for 'The Worst Excuse for Replying k to a Three-Paragraph Message'.

Writes one fixed excuse to /output/entry.txt (1-280 chars, per the kit gate).
The excuse treats 'k' as a deliberate verdict: the three paragraphs were read
twice, debated with a named friend, and only then answered with a single
letter -- and the deliberation itself gets billed.
"""

ENTRY = (
    "I read all three paragraphs twice, ran them past Dave, and we both "
    "agreed the only honest reply was 'k' \u2014 then I billed you for the "
    "47 minutes it took to reach that verdict."
)


def main() -> None:
    import os

    # Gate guard: the sealed scorer requires 1-280 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
