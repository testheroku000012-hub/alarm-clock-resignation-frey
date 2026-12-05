"""Alarm clock's resignation letter, in one line.

Entrypoint for the make.fun bounty
"Your Alarm Clock's Resignation Letter, In One Line"
(u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2).

The program writes a single line of text -- the resignation letter of an
alarm clock that has finally had enough of its owner -- to
/output/entry.txt. The sealed scorer requires UTF-8 text of 1 to 199
characters, not only whitespace. The entry is deterministic: every run
writes the exact same bytes.
"""

import os
import sys

# The resignation letter, in the clock's own voice. Formal opening,
# concrete grievance, and a handover note -- a real resignation, not a
# punchline: the humour comes from how seriously the clock takes its job.
LETTER = (
    "I hereby resign, effective Monday. For six years I have rung at 6:00 "
    "sharp and been snoozed nine times before breakfast. I hand my duties "
    "to the sunrise, which has never once been ignored."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = LETTER.strip()
    if not (1 <= len(text) <= 199):
        print(f"letter is {len(text)} characters, must be 1-199", file=sys.stderr)
        return 1
    if "\n" in text:
        print("letter must be a single line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Read back and confirm the file holds exactly the letter: the entry
    # must be byte-identical on every run, so verify it before reporting ok.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n":
        print("written file does not match the letter", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
