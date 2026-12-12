"""Leave the houseplant's note where its person will find it."""

import os
from pathlib import Path

# Polite on top, dated underneath: the plant has been keeping records.
NOTE = (
    "No hurry at all — I've pressed every brown leaf into my dry "
    "soil like dated receipts, in case you ever ask how long it's been."
)


def leave_note() -> Path:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(NOTE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    leave_note()
