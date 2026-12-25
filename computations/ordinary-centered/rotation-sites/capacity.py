"""Capacity, Pieri increments and arithmetic for the long-column family."""
from collections import Counter
from itertools import product
from math import comb
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"quadratic-core"))
from family import binary, gaussian


def colors():
    for p in range(4, 4097):
        D = comb(p+2, 2)
        assert D//3 >= p+1
        assert D-4 >= D//3
        if p >= 34:
            assert D//3 >= 5*p
        orbit = [(p-2, 2, 0), (0, p-2, 2), (2, 0, p-2)]
        assert all(sum(abs(u-v) for u, v in zip(orbit[0], row)) >= 4 for row in orbit[1:])
    assert comb(68, 2)//3 >= 67+4*8
    hits = 0
    for q in (200000, 500000, 1000000, 101, 9):
        # xi=1/q. The last two choices deliberately stress the rounding.
        I = max(512, 4*q)
        for a in (I, 10000*q, 10**30*q):
            counts = Counter()
            for i in range(a, a+1201):
                removed = i//q
                u = i-removed
                assert u == ((q-1)*i+q-1)//q
                assert 2*q*removed >= i and u >= 128
                for j in (0, i//3, i//2):
                    p = 2+u-j
                    assert 4*j <= 3*u and 2+i-j <= 2*p
                    assert p >= 34 and comb(p+2, 2)//3 >= 5*p
                counts[u] += 1
            assert max(counts.values()) <= 2
            hits += sum(v == 2 for v in counts.values())
    assert hits > 0
    print("ternary dimensions and orbits through p=4096, double preimages", hits)


def pieri(lam, h):
    # Transpose of vertical Pieri. Add a horizontal strip of length h.
    for tail in product(*(range(min(h, x-y)+1)
                          for x, y in zip(lam, lam[1:]+(0,)))):
        if sum(tail) <= h:
            w = tuple(x+y for x, y in zip(lam+(0,), (h-sum(tail),)+tail))
            assert sum(w) == sum(lam)+h
            assert all(w[i] >= x >= w[i+1] for i, x in enumerate(lam))
            yield tuple(x for x in w if x)


def labels():
    for h in [(0, 0, 0, 0), (2, 2, 2, 2), (1, 0, 3, 2), (4, 2, 3, 1)]:
        prev = None
        for t in (20, 200, 2000):
            d = {(t,): 1}
            for k in h:
                nxt = Counter()
                for lam, mult in d.items():
                    for w in pieri(lam, k):
                        nxt[w] += mult
                d = nxt
            assert all(len(w) <= 5 and w[0] >= t and sum(w[1:]) <= sum(h)
                       for w in d)
            new = {(w[0]-t,)+w[1:]: mult for w, mult in d.items()}
            assert prev is None or new == prev
            prev = new
        print("extra columns", h, "labels", len(d), "max multiplicity", max(d.values()))


def budget():
    for a in (10**10, 10**20, 10**40):
        for denominator in (2, 15, 100):
            for E in (0, a//10**6):
                for J in (a//denominator+1, a//2+5, a+4+E):
                    delta = a+4+E-J
                    for second in (0, delta//3, delta//2):
                        first = delta-second
                        r2 = second//4*4
                        r1 = r2+(first-second)//4*4
                        Xd = (2*r1-r2)//2
                        assert Xd <= first and 2*Xd+r1+r2 == 3*r1
                        s = a//(2000*denominator)+4*63
                        n = (J-s)//2+E
                        # D0 represents any clearing cost. Keep it on both sides.
                        D0 = 10*E+3
                        X = a+1-Xd-n-D0-4*s
                        assert 2*X >= J-7*s-4*E-6-2*D0
                        c1 = a+2-r1
                        e = 2*(n+D0)+J-s-E+9*s+delta-r1-r2
                        assert e == 3*c1-2*X and e % 2 == 0
    print("bottom and core degree identities and reserve inequality with clearing cost")


def family():
    for L in (4, 6, 10, 20, 60, 100):
        n = 7*L+4
        a = L+2*n-4
        c = a+2
        X = a-n-1
        assert X == 8*L-1 and n+L+1-6 == X
        assert c+L+n*(c+2)+(a-3-n)*c == a*(a+1)
        assert X+3*n+L+1 == 2*c
        assert min(n, L+1) >= 3 and X == 2*(4*L-1)+1
        mult = binary(n, 3, n)
        assert mult == gaussian(n, 3, n) >= 1
        print("L n a X", L, n, a, X, "binary multiplicity before Pieri", mult)


if __name__ == "__main__":
    colors()
    labels()
    budget()
    family()
