"""Compare ordinary and signed character calculations on both parities of p."""
from pathlib import Path
from runpy import run_path
base = Path(__file__).resolve().parents[1]
check = run_path(str(base/"consecutive-window"/"ordinary.py"))["check"]


if __name__ == "__main__":
    for lam in ((9,9,9,3), (9,9,8,3,1), (9,9,7,3,2),
                (10,10,8,2), (10,9,7,2,2), (12,10,5,2,1),
                (12,10,4,4), (12,8,6,4)):
        check(5,6,lam)
