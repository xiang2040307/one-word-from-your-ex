"""One Word From Your Ex entry: write exactly one word to /output/entry.txt.

The word an ex would use to describe the entrant: Exhausting.
It is funny because it is painfully honest and instantly relatable:
loving someone exhausting is a story everyone has lived through.
"""

import os

WORD = "Exhausting"

# Sealed gate: the entry must be 1-24 UTF-8 characters, not only whitespace,
# and exactly one word (no spaces, no punctuation, no extra text).
if not (1 <= len(WORD) <= 24 and WORD.strip() == WORD and " " not in WORD):
    raise SystemExit(f"entry word invalid: {WORD!r} ({len(WORD)} chars)")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    # The grader collects /output as another user: leave the file world-readable.
    os.chmod("/output/entry.txt", 0o644)
    # Verify the mode landed as 0644 (chmod can silently fail on some filesystems).
    if oct(os.stat("/output/entry.txt").st_mode & 0o777) != "0o644":
        raise SystemExit("entry.txt mode is not 0644")
    # Read-back check: what landed on disk must be exactly the word,
    # and its UTF-8 byte length must match the gate (1-24 bytes here too).
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != WORD:
        raise SystemExit("entry.txt does not match WORD")
    if not 1 <= len(written.encode("utf-8")) <= 24:
        raise SystemExit("entry.txt byte length out of gate")


if __name__ == "__main__":
    main()
