"""Ordinary Schur multiplicities and separate mixed-character recurrences."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "paired-sites"))
from ordinary import check


if __name__ == "__main__":
    for parts in [(12, 6, 2), (13, 5, 2), (14, 6), (12, 5, 3),
                  (11, 6, 2, 1), (10, 8, 1, 1)]:
        check(4, 5, 2, parts)
    for parts in [(18, 8, 8, 8), (16, 10, 8, 8), (15, 12, 8, 7),
                  (16, 8, 8, 7, 3)]:
        check(6, 7, 2, parts)
