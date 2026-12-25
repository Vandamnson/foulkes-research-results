"""Compare the mixed recurrence directly to the ordinary Schur coefficients."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "paired-sites"))
from ordinary import check


if __name__ == "__main__":
    # d = 4. Wide rows, a deficit, and several bottom patterns.
    for parts in [(15, 8, 4, 2, 1), (14, 7, 5, 4), (16, 8, 6),
                  (13, 11, 5, 1), (15, 9, 3, 3), (16, 7, 3, 3, 1)]:
        check(5, 6, 3, parts)
    for parts in [(13, 9, 8, 4, 1), (13, 9, 7, 3, 3),
                  (14, 8, 7, 6), (14, 11, 8, 2)]:
        check(5, 7, 2, parts)
