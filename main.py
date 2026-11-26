#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes one razor-sharp, single-line excuse (<= 200 chars) to
/output/entry.txt. Deterministic: the same line every run.

v1: meta irony — trapped in a meeting about too many meetings.
v2: sharper turn — double-booked with the actual work itself.
  The "far more important meeting" IS the work the meeting is about:
  surprise + deep office recognition, no stock wifi/cat/dentist angle.
v3: tightest cut — the meeting gets demoted to an email, and I am its
  new manager. Two beats in 84 chars: the "could have been an email"
  truth everyone recognises, reframed as a demotion (fresh angle),
  zero wasted words.
"""

import os

# v3 — demoted to an email.
EXCUSE = (
    "Can't make it \u2014 this meeting just got demoted to an email, "
    "and I'm its new manager."
)


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    assert line == line.strip() and "\n" not in line, "entry must be one line"
    line.encode("utf-8")  # must be valid UTF-8 text
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
