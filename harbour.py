"""Writes the day's departures to a file: python harbour.py <file>"""

import csv
import os
import sys
from pathlib import Path

from office import departures


def key() -> str:
    """The key for the harbour office."""
    if "HARBOUR_KEY" in os.environ:
        return os.environ["HARBOUR_KEY"].strip()
    return Path("harbour.key").read_text().strip()


def main(path: str) -> None:
    mine = key()
    found = departures(mine)
    with open(path, "w", newline="") as file:
        csv.writer(file).writerows([("time", "pier"), *found])
    print(f"asked with a key of {len(mine)} characters, got {len(found)} departures")


main(sys.argv[1])
