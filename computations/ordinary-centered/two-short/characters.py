"""Small two- and three-short-row tests in both orientations of the character."""
from pathlib import Path
from runpy import run_path
check=run_path(str(Path(__file__).resolve().parents[1]/"consecutive-window"/"ordinary.py"))["check"]


if __name__=="__main__":
    for lam in [(10,10,10),(12,10,8),(14,8,8),(10,10,8,2),(10,9,9,2),
                (12,12,6),(16,14),(18,12),(11,11,8),(11,10,9)]:
        check(5,6,lam)
