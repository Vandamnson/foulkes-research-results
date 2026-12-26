"""Ranks for joint odd translations and cubic multiples over the rationals."""
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank, deriv


def joint(f, h):
    # X1 X2 plus a sum of squares is nonsingular over Q.
    quad = [[(0, 1)]+[(i, i) for i in range(f)], [(0, 2)]]
    four = [[(i,)*4 for i in range(f)]]
    four += [[(0, 0, 0, j)] for j in range(1, h)]
    assert rank([deriv(quad[0], i) for i in range(f)]) == f
    mat = []
    for i in range(2):
        for a in range(f):
            mat.append({(i, j, w): v for j, form in enumerate(four)
                        for w, v in deriv(form, a).items()})
    for j in range(h):
        for a in range(f):
            mat.append(Counter((i, j, tuple(sorted(w+(a,))))
                               for i in range(2) for w in quad[i]))
    return rank(mat)


def three(f):
    forms = [[(i,)*3 for i in range(f)],
             [tuple(sorted((i, i, (i+1) % f))) for i in range(f)], [(0, 1, 2)]]
    mat = []
    for i in range(3):
        for a in range(f):
            mat.append({(min(i, j), max(i, j), w): (1 if j > i else -1)*v
                        for j in range(3) if j != i
                        for w, v in deriv(forms[j], a).items()})
    return rank(mat)


if __name__ == "__main__":
    n = 0
    for f in range(3, 30):
        assert three(f) == 3*f
        for h in (1, 2, 3, min(f, 6)):
            assert joint(f, h) == (h+2)*f
            n += 1
    print("simultaneous translations", n, "full column ranks")
    print("three cubic rows in dimensions 3 to 29, all ranks 3f")
    print("smallest joint rank", joint(3, 1), "separate ZZ positions", 3)
