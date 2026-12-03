#!/usr/bin/env python3
"""Write the competition's one-line pitch to the grader's file.

The whole program is a delivery mechanism: one sentence goes into
``entry.txt`` and the judge reads it from there. No network access,
no command-line arguments, no third-party packages -- just the
standard library and a single string.

Why this pitch works: it treats the mismatch as the reason to buy.
A bald head is the smoothest surface a comb will ever meet, so the
comb is sold for what it can honestly do there -- polish the shine
and massage the scalp -- instead of pretending the hair exists.
"""

import os
from pathlib import Path

#: The sales sentence. One line, comfortably under the competition's
#: 199-character ceiling. The price closes the sentence now, as the
#: nudge, after the reason and the two benefits have landed.
PITCH = "Sir, a head this smooth doesn't need hair \u2014 it needs the Gentleman's Comb: twenty-one polished teeth that polish your shine and massage the scalp beneath, yours for only $9.99."

#: Longest sentence the gate accepts.
LIMIT = 199


def _check(text):
    """Refuse to write anything the gate would reject."""
    problems = []
    if not text.strip():
        problems.append("pitch is empty")
    if len(text) > LIMIT:
        problems.append(
            "pitch runs %d characters, over the %d limit" % (len(text), LIMIT)
        )
    if "\n" in text or "\r" in text:
        problems.append("pitch must stay on one line")
    if problems:
        raise SystemExit("invalid pitch: " + "; ".join(problems))


def _destination():
    """Where the grader looks: $MAKEFUN_OUTPUT_DIR, else /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def run():
    _check(PITCH)
    target = _destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PITCH, encoding="utf-8")
    print("wrote %d characters to %s" % (len(PITCH), target))


if __name__ == "__main__":
    run()
