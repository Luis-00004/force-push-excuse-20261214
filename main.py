#!/usr/bin/env python3
"""Friday force-push excuse entry: the archivist consolidates the lore.

Writes the one-line entry to /output/entry.txt (creating parent
directories as needed). Set OUTPUT_PATH to override the destination,
e.g. for local testing. Takes no command-line arguments and always
writes byte-identical output.
"""

import os
from pathlib import Path

LINE = "Good news: main is clean. I consolidated 47 commits named 'fix' into one confident rewrite of history — sorry, future archaeologists, the lore is gone."


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
