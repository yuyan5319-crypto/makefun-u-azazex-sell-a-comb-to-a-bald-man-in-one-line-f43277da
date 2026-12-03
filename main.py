"""Sell a Comb to a Bald Man in One Line.

Writes a single sales line (under the 199-character cap) to
/output/entry.txt, as the competition rules require.

The pitch: flip the mismatch into the reason -- a head this smooth
doesn't need hair, it needs a comb. The comb's real job on a bald
head is polishing the shine and massaging the scalp beneath it.
"""

import os
import sys

MAX_CHARS = 199

LINE = (
    "Sir, a head this smooth doesn't need hair \u2014 it needs the "
    "Gentleman's Comb, only $9.99: twenty-one polished teeth that "
    "polish your shine and massage the scalp beneath."
)


def validate(line: str) -> None:
    """The gate: 1-199 UTF-8 characters, one line, not only whitespace."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} cap")


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    sys.exit(main())
