#!/usr/bin/env python3
"""The hundred-play pitch: one stage, one hundred plays, one night.

A hundred writers, ninety seconds each, and an audience that votes
with its feet — the plays that survive the night earn a full run and
the rest become legends told in the bar afterwards. Cheap to stage,
impossible to forget. The pitch is stored as one long literal and
written out through codecs with an explicit UTF-8 encoding, after a
check that it fits the 1-800 character gate. Stdlib only.
"""

import codecs
import os

PITCH = (
    "THE HUNDRED-PLAY PITCH: one stage, one hundred plays, one night. "
    "A hundred writers each get ninety seconds — a breakup, a heist, a ghost who files taxes — "
    "and the audience votes with their feet, staying for the stories that earn it. "
    "No sets, no safety net, just actors, a chair, and a light. "
    "The plays that survive the night get a full run; the rest become legends told in the bar afterwards. "
    "Cheap to stage, impossible to forget — theatre the way it started: a room, a story, and people who stayed."
)
LIMIT = 800
FILENAME = "/output/entry.txt"


def main():
    text = PITCH.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit("pitch is %d chars, gate is 1-%d" % (len(text), LIMIT))
    os.makedirs(os.path.dirname(FILENAME), exist_ok=True)
    with codecs.open(FILENAME, "w", encoding="utf-8") as out:
        out.write(text)
    print("pitch written: %s holds %d characters" % (FILENAME, len(text)))


if __name__ == "__main__":
    main()
