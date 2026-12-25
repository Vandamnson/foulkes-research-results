"""Direct plethysm and separate mixed recurrences at the quadratic core."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"paired-sites"))
from ordinary import check


if __name__ == "__main__":
    for parts in [(14, 6), (13, 7), (12, 8), (11, 9),
                  (11, 7, 2), (10, 7, 2, 1), (12, 5, 2, 1)]:
        check(4, 5, 2, parts)
    for parts in [(14, 10, 10, 8), (12, 10, 10, 10), (16, 10, 9, 7),
                  (12, 12, 10, 8), (13, 10, 10, 8, 1)]:
        check(6, 7, 2, parts)
