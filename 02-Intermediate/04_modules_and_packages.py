"""Module imports, wildcard export control (__all__), and collections.Counter."""

import math as m
from collections import Counter
from pathlib import Path

# Restricts wildcard exports when imported via `from module import *`
__all__ = ["vote_counts"]

votes = ["Python", "SQL", "Python", "Docker", "Python", "SQL"]
vote_counts = Counter(votes)

if __name__ == "__main__":
    print(f"Vote counts: {dict(vote_counts)}")
    print(f"Top winner:  {vote_counts.most_common(1)}")
    print(f"Math square root: {m.sqrt(49)}")
    print(f"Current script:   {Path(__file__).name}")