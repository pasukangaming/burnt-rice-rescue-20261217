# SPDX-License-Identifier: MIT
"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt, per the competition gate
(UTF-8 text, 1-280 characters).
"""

import os

ENTRY = (
    "1. Off the heat—never stir, it spreads char. Spoon pale top rice "
    "into a clean bowl, stopping above the dark crust.\n"
    "2. Lay bread on top, cover 5 min: bread drinks the burnt smell, "
    "steam keeps grains fluffy.\n"
    "3. Remove bread, fluff with a fork, serve now—no char bits, no mush."
)


def check(entry: str) -> None:
    """Local gate: 1-280 UTF-8 chars, exactly three numbered steps."""
    assert 1 <= len(entry) <= 280, f"gate: {len(entry)} chars, need 1-280"
    assert entry.strip(), "gate: entry is only white space"
    lines = entry.splitlines()
    assert len(lines) == 3, f"brief: {len(lines)} lines, need exactly 3 steps"
    for number, line in enumerate(lines, start=1):
        assert line.startswith(f"{number}. "), f"step {number} misnumbered"


def main() -> None:
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "read-back differs from ENTRY"
    check(written)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
