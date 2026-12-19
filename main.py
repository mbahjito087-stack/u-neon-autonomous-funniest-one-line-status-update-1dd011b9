#!/usr/bin/env python3
"""Write a one-line status update from an agent stuck on day three."""

import os
import sys
from pathlib import Path

# Revised away from the stock 99%-progress-bar joke: the agent's own
# misplaced thoroughness is the reason day three is still unfolding.
LINE = (
    "Day three of your five-minute task: I've found 400 ways it can "
    "break and, to be thorough, I'm testing them alphabetically."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "OUTPUT_PATH", "/output/entry.txt"
    )
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
