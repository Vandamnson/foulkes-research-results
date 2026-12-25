"""Top core contractions on a block carrying every row letter at each site."""
from pathlib import Path
import sys
from math import factorial
from itertools import product, permutations
base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base/"full-rows"))
from operators_check import op, times, site, combine, der, restrict, joint
from operators import parity


def packed(f, L, cols):
    d = len(cols)
    rows = tuple(range(L))
    def terms(col):
        for w in product([i for i, z in enumerate(col) if z], repeat=d-1+L):
            c = 1
            for i in w:
                c *= col[i]
            yield site(w, rows), c
    entries = [combine(terms(col)) for col in cols]
    out = times(*entries, f)
    for v in rows:
        for i in range(d):
            out = der(out, 'K', i, v)
    return out


def expected(L, cols):
    from math import prod
    d = len(cols)
    det = sum(parity(pi)*prod(cols[j][i] for j, i in enumerate(pi))
              for pi in permutations(range(d)))
    sign = (-1)**((d*(d-1)//2)*(L*(L-1)//2))
    return sign*det**L*(factorial(d-1+L)//factorial(d-1))**d*prod(
        sum(e**(d-1) for e in col) for col in cols)


if __name__ == "__main__":
    for d, maxL in [(2, 5), (3, 4), (4, 3)]:
        op.d = op.w = d
        op.hit.cache_clear()
        for L in range(1, maxL+1):
            cols = [tuple(int(i == j) for i in range(d)) for j in range(d)]
            f = site(tuple(range(d)), (0,))
            out = packed(f, L, cols)
            joint(out, tuple(range(L)), True)
            assert restrict(out, 1) == combine([(f, expected(L, cols))])
            print("d L", d, L, "terms", len(out), "scalar", expected(L, cols))
    op.d = op.w = 3
    op.hit.cache_clear()
    for L in [1, 2, 3]:
        for cols in [[(1, 2, 0), (2, -1, 0), (0, 0, 2)],
                     [(1, 1, 0), (1, 1, 0), (0, 0, 1)]]:
            f = site((0, 1, 2), (0,))
            out = packed(f, L, cols)
            joint(out, tuple(range(L)), True)
            assert restrict(out, 2) == combine([(f, expected(L, cols))])
            print("two-letter block, L", L, "scalar", expected(L, cols))
