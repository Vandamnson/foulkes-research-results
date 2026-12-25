"""Ordinary weight counts, mixed character cross-checks and the first failed width test."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "marked-factors"))
from comparison import ordinary, multiplicity, exterior, reductions
from stable import coefficients, value


def check(lam):
    assert len(lam) == 5 and sum(lam) == 30
    x = tuple(i-7 for i in lam if i > 7)
    w = tuple(7-i for i in reversed(lam) if i < 7)
    v = tuple(i for i in lam if i > 0)
    S, T = ordinary(5, 6, v), ordinary(6, 5, v)
    assert S == multiplicity(5, w, x, 1)
    assert T == multiplicity(6, (7,)+w, x, 2)
    assert S <= T
    print("a b", 5, 6, "lambda", v, "S T", S, T)
    exterior.cache_clear()
    reductions.cache_clear()
    return S


first = check((10, 7, 5, 5, 3))
for lam in ((9, 8, 6, 6, 1), (9, 7, 6, 5, 3), (9, 9, 6, 4, 2),
            (10, 10, 6, 4, 0)):
    check(lam)
A = coefficients(4, 3)
second = value(A, 11, 1, 2, 5, 3)
assert second == multiplicity(11, (10, 8, 2), (3, 3, 3), 1)
assert (first, second) == (0, 4)
print("L=-2 E=2 delta=(5,3) width bound 2, m=1 actual", first, "m=3 stable", second)
