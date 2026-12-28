"""Direct Fischer products in the determinant and one extra slot."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb, factorial, prod
from identity import parity, transfer

assert __debug__


def mult_det(p, m, k):
    out = Counter()
    for order in permutations(range(k)):
        sg = parity(order)
        for t, c in p.items():
            v = list(t)
            for i, j in enumerate(order):
                v[m*i+j] += 1
            out[tuple(v)] += sg*c
    return {t: x for t, x in out.items() if x}


def test(l, d, c, r):
    # determinant degree d+1, last degree d+1+c, excess r
    m = l+1
    rem = d+1+c-r
    assert max(0, c) <= r and 0 <= rem <= d+1
    u = [0]*m**2
    u[l*m] = r
    g = {tuple(u): 1}
    for _ in range(d+1-rem):
        g = mult_det(g, m, l)
    for _ in range(rem):
        g = mult_det(g, m, m)
    metric = {t: v*prod(factorial(a) for a in t) for t, v in g.items()}
    norm = sum(v*metric[t] for t, v in g.items())
    if c == -1:
        s = {t[-m:]+t[m:-m]+t[:m]: v for t, v in g.items()}
        A = transfer(s, 0, l, m)
        scalar = Fraction(sum(v*metric.get(t, 0) for t, v in A.items()), norm)
        assert scalar == Fraction((-1)**rem*(r+l), comb(r+l, l-1))
    u = Counter()
    for i in range(l):
        u.update(transfer(transfer(g, i, l, m), l, i, m))
    assert {t: v for t, v in u.items() if v} == {t: v*r*(l+r-c) for t, v in g.items() if r}
    return len(g)


if __name__ == "__main__":
    n = a = peak = 0
    for l, maxd in [(2, 6), (3, 3), (4, 1), (5, 0)]:
        for d in range(maxd+1):
            for c in (-1, 1, 2, 3):
                for r in range(max(0, c), d+2+c):
                    peak = max(peak, test(l, d, c, r))
                    n += 1
                    a += int(c == -1)
    print("Fischer compressions", a, "mixed Casimir eigenvectors", n, "largest support", peak)
