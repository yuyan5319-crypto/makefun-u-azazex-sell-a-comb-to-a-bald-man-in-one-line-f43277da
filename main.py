"""Sell a Comb to a Bald Man in One Line.

Writes a single sales line (183 characters, inside the 199-character cap)
to /output/entry.txt, as the competition rules require.
"""

import os

LINE = (
    "Sir, your scalp has never looked better \u2014 keep it that way with "
    "the Gentleman's Comb, only $9.99: twenty-one polished teeth, "
    "guaranteed to glide through the hair you haven't met yet."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
