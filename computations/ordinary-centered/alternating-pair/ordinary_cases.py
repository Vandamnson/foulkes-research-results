"""Compare direct characters at five and six columns with the mixed counts."""
from runpy import run_path
from pathlib import Path
check=run_path(str(Path(__file__).resolve().parents[1]/"consecutive-window"/"ordinary.py"))["check"]


if __name__=="__main__":
    for shape in [(9,9,8,4),(9,9,7,5),(9,9,6,6),(9,8,8,5),(9,8,7,6),
                  (9,9,7,4,1),(9,8,7,5,1),(9,7,7,6,1),(9,7,6,6,2),
                  (10,10,6,4),(10,10,4,4,2),(10,8,6,4,2)]:
        check(5,6,shape)
