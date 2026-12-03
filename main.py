"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: a predicted end-of-the-world date
plus a short funny reason, per the bounty gate (UTF-8, 1-200 characters,
a single line, not only whitespace).

Why this line: the judge rewards a date that fits the joke as one idea,
a surprise instead of an obvious pun, and a fresh scenario. Leap day is
the one calendar date that only exists once every four years, so a
grievance about it is a joke only February 29 can tell -- the date and
the reason are the same idea. The bureaucratic twist (suing the
calendar, collecting the debt as back pay) is the surprise:
the world does not end in fire or robots, it ends on a legal technicality.
The punchline lands on "back pay": leap day only exists once every four
years, so it is owed time -- and it collects all of it at once.
"""

import os

# The prediction. 131 characters, one line, date + funny reason.
LINE = (
    "February 29, 2028: the world ends when leap day sues the calendar "
    "for discrimination, wins, and takes the rest of time as back pay."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text != text.splitlines()[0]:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
