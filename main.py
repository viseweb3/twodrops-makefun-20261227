"""Two Drops Left: the passive-aggressive coffee machine note.

Polite on the surface, sharp underneath: the two drops become a
"bold minimalist statement" by an unnamed artist, and the rest of
the office will make coffee like it is a shared appliance. Family
friendly, one line, inside the 180-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "To the artist who left two drops: a bold minimalist statement. "
    "The rest of us will be over here, making coffee like it's a shared appliance."
)
LIMIT = 180


def render() -> str:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()
    assert ENTRY.endswith(".") and "two drops" in ENTRY
    return ENTRY


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
