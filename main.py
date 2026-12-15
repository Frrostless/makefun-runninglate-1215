"""Writes the running-late excuse for the make.fun bounty."""

import os
from pathlib import Path

# The entry: already there, defeated by the last twenty minutes.
ENTRY = 'I was ready at 8:10, sat down "for one second," and woke up fluent in a dream where I had already arrived and been praised.'

assert 1 <= len(ENTRY) <= 200, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
