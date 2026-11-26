#!/usr/bin/env python3
"""One Word for the Boss.

Writes a single word describing the boss to /output/entry.txt.
Standard library only, no network, deterministic.

The word: "Meetingaholic".

Why it beats the obvious picks: "Micromanager" is the first word
everyone reaches for, and "Strict" or "Bossy" just restate the job
title. Meetingaholic is funny by itself and painfully true of bosses
everywhere: the boss who schedules a meeting to plan the next meeting,
who turns a five-minute question into a calendar invite, who measures
leadership in hours spent in a room together. It is one word, thirteen
letters, instantly readable, and it makes the reader laugh, then nod:
everyone has had that boss, and everyone knows the calendar never lies.
"""
import os

WORD = "Meetingaholic"


def main() -> None:
    text = WORD.strip()
    assert 1 <= len(text) <= 30, f"word is {len(text)} characters"
    assert text.isalpha(), "entry must be a single word"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
