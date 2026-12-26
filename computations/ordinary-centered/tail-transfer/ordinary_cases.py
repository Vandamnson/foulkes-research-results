"""Even consecutive cases with both later row and deficit letters."""
from pathlib import Path
from runpy import run_path
check=run_path(str(Path(__file__).resolve().parents[1]/"consecutive-window"/"ordinary.py"))["check"]


if __name__=="__main__":
    for lam in ((10,9,8,3),(10,9,7,3,1),(10,8,8,3,1),(11,10,6,2,1),
                (12,9,6,3),(12,8,6,2,2),(13,9,5,2,1),(14,9,3,3,1)):
        check(5,6,lam)
