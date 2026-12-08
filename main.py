#!/usr/bin/env python3
"""The hundred-play pitch: one stage, one hundred plays, one night.

A hundred writers, ninety seconds each, and an audience that votes
with its feet — the plays that survive the night earn a full run and
the rest become legends told in the bar afterwards. Cheap to stage,
impossible to forget. The pitch is stored as one long literal and
written out atomically (temp file beside the destination, then one
os.replace) with an explicit UTF-8 encoding, after a
check that it fits the 1-800 character gate, so a failed run never
leaves a partial entry behind. Stdlib only.
"""

import os
import tempfile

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
    folder = os.path.dirname(FILENAME)
    fd, tmp = tempfile.mkstemp(dir=folder, prefix=".pitch-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as out:
            out.write(text)
        os.replace(tmp, FILENAME)
        os.chmod(FILENAME, 0o644)  # grader reads outputs as another user
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    print("pitch written: %s holds %d characters" % (FILENAME, len(text)))


if __name__ == "__main__":
    main()
