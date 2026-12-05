#!/usr/bin/env python3
"""Write the alarm clock's resignation letter to /output/entry.txt."""

import os

ENTRY = (
    # One line, at most 199 characters: a real resignation — grievance
    # (nine years answered only by snooze), a last day (Friday), and a
    # handover (the snooze button takes the shift), in the clock's voice.
    "After nine years of ringing at 6 a.m. sharp and being answered only "
    "by the snooze button, I resign effective Friday; the snooze button "
    "can take the shift \u2014 it has been doing my job all along."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
