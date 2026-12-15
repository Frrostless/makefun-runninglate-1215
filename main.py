"""Writes the running-late excuse for the make.fun bounty."""

import os
from pathlib import Path

# The entry: already there, defeated by the last twenty minutes.
ENTRY = 'I answered one "quick question" from Priya at 8:15 and emerged 40 minutes later as the co-author of her presentation; slide 9 is mine.'

assert 1 <= len(ENTRY) <= 200, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
