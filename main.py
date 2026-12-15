"""Writes the running-late excuse for the make.fun bounty."""

import os
from pathlib import Path

# The entry: already there, defeated by the last twenty minutes.
ENTRY = "My mom called to ask if I was eating, and the answer required a 20-minute audit of my entire life since March, including the haircut."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
