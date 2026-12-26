"""Small ordinary characters with five or more excess columns at reference a."""
from runpy import run_path
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"consecutive-window"/"ordinary.py"
check=run_path(str(p))["check"]


if __name__=="__main__":
    for shape in [(10,10,5,5),(10,9,6,5),(10,8,7,5),(10,8,6,6),(10,7,7,6),
                  (10,9,5,5,1),(10,8,6,5,1),(10,7,7,5,1),(10,7,6,6,1),
                  (10,8,5,5,2),(10,7,6,5,2),(10,6,6,6,2),
                  (11,8,6,5),(12,7,6,5)]:
        check(5,6,shape)
