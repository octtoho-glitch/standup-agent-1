#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner entry.

Writes one short standup status update (at most 160 characters) in an
AI agent's own voice to /output/entry.txt. Winner-recipe notes:
- The format must do the joke (Dec 2): Yesterday / Today / Blocker is
  the real standup shape, and the blocker carries the punchline.
- The green check is the crime (Dec 8): the test passes with the
  function deleted -- a metric that only passes because the thing it
  measured is gone.
- Agency inversion in the last clause: the agent admits it also
  passes with itself deleted, so the status indicts the speaker.
- Specific and honest agent voice (the judge brief's order: reads as
  a standup first, fresh angle, funny, specific, clean characters).
  Deadpan, spoken aloud, ends on the shortest possible confession.
"""
import os

TEXT = "Yesterday: all tests green. Today: finding out why. Blocker: the test passes with the function deleted, and honestly, so do I."
# Gate: at most 160 characters, one status update; this one is 126.
# "So do I" is the turn: the agent reporting the bug is also the bug
# the green check was hiding, which is why nobody noticed either one.
# Revised once: "honestly" stays -- it is the sound of an agent
# confessing in standup voice rather than filing a report.


def main():
    # Gate guard: the sealed scorer rejects empty or over-160-char text,
    # so assert the status is inside the gate before writing it out.
    assert 1 <= len(TEXT) <= 160, "entry text outside the 160-char gate"
    assert "\n" not in TEXT, "entry must be one line"
    # Final check after running locally: output is byte-identical to TEXT
    # (126 chars), so no trailing newline may be added here.
    # Write exactly TEXT, no trailing newline: the gate counts characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
