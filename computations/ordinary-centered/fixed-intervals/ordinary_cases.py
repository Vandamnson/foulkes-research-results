"""Run ordinary character checks at m=3 with at least seven excess columns."""
from pathlib import Path
from runpy import run_path
base = Path(__file__).resolve().parents[1]
check = run_path(str(base/"consecutive-window"/"ordinary.py"))["check"]


if __name__ == "__main__":
    for lam in ((10,10,10), (10,10,9,1), (10,10,8,2), (10,10,7,3),
                (10,10,6,3,1), (11,11,5,3), (12,8,7,2,1), (14,7,5,2,2)):
        check(5,6,lam)
