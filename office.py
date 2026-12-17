"""Stands in for the harbour office, whose real service is on the internet. It knows its keys by their
SHA-256 hash alone, and like the real one it answers everybody, each with the departures they may see."""

import hashlib

KNOWN = "e3f559c7585200cfdc8a8077fff384d8d6fbd349249a53f7ebcec1e8e6a75868"
DEPARTURES = [
    ("06:40", "2"),
    ("09:05", "1"),
    ("12:30", "2"),
    ("17:50", "3"),
    ("22:15", "1"),
]


def departures(key: str) -> list[tuple[str, str]]:
    """The time and the pier of each departure that the owner of this key may see."""
    return DEPARTURES if hashlib.sha256(key.encode()).hexdigest() == KNOWN else []
