"""Compare the ordinary symmetric powers directly with the mixed character test."""
from itertools import permutations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cubic-projection"))
from counts import multiplicity, exterior, reductions


def ordinary(a, b, lam):
    # Each weight of Sym^b occurs once. Count multisets by bounded knapsack,
    # using the first coordinate as the implicit remainder.
    bounds = tuple(x+len(lam)-1-i for i, x in enumerate(lam))[1:]
    basis = [w for w in product(*(range(min(n, b)+1) for n in bounds)) if sum(w) <= b]
    W = [{} for _ in range(a+1)]
    W[0][(0,)*len(bounds)] = 1
    for v in basis:
        for i in range(1, a+1):
            for w, c in W[i-1].items():
                t = tuple(x+y for x, y in zip(w, v))
                if all(x <= n for x, n in zip(t, bounds)):
                    W[i][t] = W[i].get(t, 0)+c
    out = 0
    for p in permutations(range(len(lam))):
        wt = tuple(n-i+p[i] for i, n in enumerate(lam))
        sg = (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        if min(wt) >= 0:
            out += sg*W[a].get(wt[1:], 0)
    return out


def check(a, b, r, e, lam, mixed):
    c = b+e
    assert sum(lam) == a*b and len(lam) == a-r and c % 2 == 1
    x = tuple(n-c for n in lam if n > c)
    beta = tuple(c-n for n in reversed(lam) if n < c)
    S, T = ordinary(a, b, lam), ordinary(b, a, lam)
    assert 0 < S <= T
    if mixed:
        y = (c,)*r+beta
        assert S == multiplicity(a, y, x, e)
        assert T == multiplicity(b, (c,)*(b-a)+y, x, e+b-a)
        exterior.cache_clear()
        reductions.cache_clear()
    print("a b r e", a, b, r, e, "lambda", lam, "mixed", mixed, "S T", S, T)


if __name__ == "__main__":
    check(4, 5, 3, 0, (20,), True)
    check(5, 6, 3, 1, (23, 7), True)
    check(5, 7, 3, 0, (28, 7), False)
    check(6, 7, 3, 0, (28, 7, 7), True)
    check(6, 7, 3, 0, (25, 10, 7), True)
    check(6, 7, 3, 0, (29, 7, 6), True)
    check(7, 8, 4, 1, (38, 9, 9), False)
    check(8, 9, 5, 0, (54, 9, 9), False)
    check(9, 10, 6, 3, (66, 13, 11), False)
