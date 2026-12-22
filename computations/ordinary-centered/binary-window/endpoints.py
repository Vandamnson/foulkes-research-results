"""Check the arithmetic envelope, shuffles and two character extractions."""
from itertools import combinations
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"fixed-columns"))
from characters_fixed import series
assert __debug__


def envelope():
    total = ties = 0
    for L in range(4, 33):
        for m in range(1, min(L, 13)):
            b = L+m
            for h in range(m):
                a = L+h
                for s in range(L, a+1):
                    u, k = a-s, b-s
                    for i in range(k+1):
                        last = (u+i)*(k-i)
                        assert last <= (m+h)**2//4
                        if i <= u:
                            assert (k+i)*(u-i) <= last
                        for l in range(i+1):
                            c = a+k-l
                            W = l*(s-l+1)+i*(u+k-1)
                            cost = 2*(s-L)*c+a*b-s*c+W+last
                            other = a*m-L*k+L*l-comb(l, 2)+i*k-comb(i+1, 2)
                            assert cost == 2*other <= 2*a*m
                            total += 1
                            ties += cost == 2*a*m
    print("envelope indices", total, "arithmetic ties", ties)


def shuffles():
    cases = rejected = possible = 0
    for L in range(6, 23):
        for m in range(1, L-3):
            b = L+m
            for R in range(m+2, L-1):
                for x, y in combinations(range(1, L+1), 2):
                    inv = x+y-3
                    if inv == 0:
                        continue
                    trans = [i for i in range(1, L+1) if i not in (x, y)]
                    # Minimal number of nonzero gamma parts forced by at
                    # least R parts >= 2 and all other tail parts >= 1.
                    forced = max((t for j, t in enumerate(trans)
                                  if (2 if j < R else 1) > j+3-t), default=0)
                    cases += 1
                    if b-forced <= inv:
                        rejected += 1
                        continue
                    assert trans[-1] == L and b-forced == m
                    assert y > trans[0]
                    possible += 1
    print("shuffle and row counts", cases, "excluded", rejected, "remaining", possible)


def examples():
    for a, g, h, r, w, B in [(100, 1, 10, 4, 5, 2000), (13, 1, 2, 2, 1, 43)]:
        b, L, m = a+g, a-h, h+g
        q = r+w
        nu = (q,)+(r,)*(L-3)
        D = sum(abs(i-r) for i in nu)+r*m
        A = a*b-sum(nu)-B
        assert A >= B > q+a*m and A-B >= (h+m)**2//4
        cost = r+2*w+D+2*(r == 2)
        assert cost <= a and nu.count(q) < m
        print("a b A B", a, b, A, B, "D cost", D, cost)
        if a == 13:
            shape = tuple(sum(i >= t for i in nu) for t in range(1, q+1))
            # Reference width zero and transposed letters, in contrast
            # to the two positive-width calculations in incidence.py.
            values = tuple(series(n, f, 0, q, 0, True)(shape, (), B)
                           for n, f in ((a, b), (b, a)))
            assert values == (1040100, 3792950)
            print("transposed tail", shape, "multiplicities", values)


def negative():
    # At U_205 no reflection term is possible in the string convolution.
    # Removing binary grades I leaves second row 7-sum(I) on the other sites.
    values = []
    for j in range(4):
        get = series(15-j, 16, 0, 3, 0, True)
        values.append(sum(get((10, 10, 1), (), 7-sum(I))
                          for I in combinations(range(5), j) if sum(I) <= 4))
    assert sum((-1)**j*x for j, x in enumerate(values)) == -1
    print("outer terms at U_205", values, "alternating sum -1")


if __name__ == "__main__":
    envelope()
    shuffles()
    examples()
    negative()
