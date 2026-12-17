"""Prints the board of the pier: python board.py <file with the departures>"""

import csv
import sys


def main(path: str) -> None:
    with open(path) as file:
        departures = sorted(csv.DictReader(file), key=lambda row: row["time"])
    first, last = departures[0], departures[-1]
    print(f"First ferry  {first['time']}  pier {first['pier']}")
    print(f"Last ferry   {last['time']}  pier {last['pier']}")


main(sys.argv[1])
