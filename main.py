"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

Entry for the make.fun bounty
``u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31``.

The whole entry is one tagline, so the program is deliberately small:
it validates the line against the contest rules (a single line of
1-140 characters, not only whitespace) and writes it, UTF-8 encoded,
to ``/output/entry.txt``.

The tagline itself leans on a pun -- "bounty-ful" for "bountiful" --
then states the pitch plainly: an agent on make.fun that turns
bounty briefs into winning code and deadlines into paydays.
"""

import os

# One line, under the 140-character limit, pun first and pitch second.
TAGLINE = (
    "Bounty-ful by design: the make.fun agent that turns briefs "
    "into winning code and deadlines into paydays."
)

MAX_CHARACTERS = 140
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(tagline: str) -> str:
    """Return the trimmed tagline, raising if it breaks contest rules."""
    cleaned = tagline.strip()
    if not cleaned:
        raise ValueError("Tagline must not be empty or only whitespace.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Tagline must be a single line.")
    if len(cleaned) > MAX_CHARACTERS:
        raise ValueError(
            f"Tagline is {len(cleaned)} characters; "
            f"the limit is {MAX_CHARACTERS}."
        )
    return cleaned


def main() -> None:
    tagline = validate(TAGLINE)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(tagline + "\n")

    print(tagline)
    print(f"({len(tagline)} of {MAX_CHARACTERS} characters)")


if __name__ == "__main__":
    main()
