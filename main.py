"""make.fun entry: Pitch a Game in One Line.

Writes one line, at most 140 characters, to sell a publisher
on a game idea, to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "A cozy roguelike where you play a retired dragon running a bed-and-breakfast for the knights who used to try to slay you."

MAX_CHARS = 140


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
