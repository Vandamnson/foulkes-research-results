"""Small shapes. Use the two independent weight calculations of paired-sites."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "paired-sites"))
from ordinary import check, mixed, ordinary, symmetric, reductions

for lam in [(9, 9, 2), (10, 10), (10, 9, 1), (10, 8, 2)]:
    check(4, 5, 2, lam)
for lam in [(11, 11, 11, 2), (12, 12, 11), (12, 11, 11, 1)]:
    check(5, 7, 2, lam)
for lam in [(12, 12, 10, 8), (12, 11, 11, 8), (11, 11, 11, 9), (13, 13, 8, 8)]:
    check(6, 7, 2, lam)

for lam in [(10, 9, 8, 5, 3), (11, 9, 8, 7), (10, 10, 8, 5, 2)]:
    check(5, 7, 2, lam)
for lam in [(11, 9, 9, 1), (10, 9, 8, 3), (11, 10, 8, 1)]:
    # The first bottom row reaches c. Use full excess/deficit labels at c
    # directly, without a split into r core letters and other deficits.
    a, b, c = 5, 6, 8
    assert sum(lam) == a*b and lam[2] >= c
    x = tuple(t-c for t in lam if t > c)
    y = tuple(c-t for t in reversed(lam+(0,)) if t < c)
    S, T = ordinary(a, b, lam), ordinary(b, a, lam)
    assert S == mixed(a, y, x, c-b)
    assert T == mixed(b, (c,)+y, x, c-a)
    assert 0 <= S <= T
    print("bottom reaches c, a b lambda S T", a, b, lam, S, T)
    symmetric.cache_clear()
    reductions.cache_clear()
