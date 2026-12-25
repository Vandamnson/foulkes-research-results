"""Check the orbit counts, dimension margins, site budgets and positive family."""
from math import comb
from itertools import combinations_with_replacement
from fractions import Fraction


def types(d, p):
    return comb(d+p-1, d-1)


def ground(d):
    return types(d, d-1)


def planes():
    for d in range(4, 65):
        for p in range(d+1, 3*d+11):
            D = types(d, p)
            short = (d//2)*types(d//2, p//2)
            assert 2*short <= D and D >= 6*d
            assert 3*types(d-1, p-1) <= D
        old = d-1
        assert types(d, d)-d >= types(old, old)
        assert types(d, d-2)-d >= types(old, old-2)
        assert ground(d)-1 >= ground(old)
        source = old*(old-1)//2+(ground(old)-1 if old > 3 else 0)
        assert ground(d)-d*d > source
    print("dimension, orbit and exponent bounds for 4 <= d <= 64")
    for d, p in ((4, 5), (4, 6), (4, 8), (5, 10), (6, 9), (6, 12), (8, 10)):
        full = 0
        for w in combinations_with_replacement(range(d), p):
            powers = tuple(w.count(i) for i in range(d))
            full += all(powers != powers[j:]+powers[:j] for j in range(1, d))
        assert full % d == 0 and full-d >= types(d-1, p-1)
        print("d p", d, p, "mixed full orbits", full//d-1,
              "short monomials", types(d, p)-full)


def columns():
    total = 0
    for d in [64, 100, 128, 255, 512]:
        for r in [2, 3, 5]:
            for p in [d-r, d, 2*d, d*d]:
                B = sum(comb(d, i)*comb(p-1, i-1)
                        for i in range(d//4+1, min(d, p)+1))
                assert 10*B >= 3*types(d, p) and B >= types(r, p-d+r)
        f0 = d//32
        assert 4*(2*f0+(d-1).bit_length()) <= d
        for E in [0, 1, d-1, d, d+1, d*d+7]:
            blocks = 2*((E+2*f0-1)//(2*f0))
            assert blocks*f0 >= E
            for L in [1, 2, d, d**3]:
                f = [L+E//d+(i < E % d) for i in range(d)]
                goal = 8*(d+1)*(1+max(f))
                l = [(goal-(d-1)*z+d-3)//(d-2) for z in f]
                M = d*L+E+d
                added = E+d*blocks+d*L+sum(l)
                assert added <= 100*M
                assert all(goal <= (d-1)*z+(d-2)*k < goal+d
                           for z, k in zip(f, l))
                # Column factors, separate final letters and determinant twists.
                assert sum(L+(d-1)*z+(d-2)*k for z, k in zip(f, l)) + sum(l) \
                    + d*((d-1)*blocks-L) == (d-1)*added
                total += 1
    print(total, "column and site degree checks, including determinant shifts")


def family():
    for t, n in [(50, 10), (50, 50), (500, 500), (5000, 5000), (10**6, 100)]:
        p = 6*t+4
        h = comb(p+4, 2)
        L = (p-1)*h+1
        J = p*h*n
        a, b, c = J-9, J-8, J-6
        assert c % 2 == 0 and h*n <= a-3
        assert n*(c+L)+(h-1)*n*(c+1)+(a-3-h*n)*c == a*b
        assert a-h*n >= 9*L and (a-h*n) % 3 == 0
        assert (h-56)*n > 0
        # Two fixed band tests, a single first row and the excess height.
        ratios = [Fraction(x, a) for x in
                  (4*L, n*(L-11), n*(L-1000), h*n)]
        print("t n", t, n, "a", a, "4L/a H11/a H1000/a height/a",
              *(format(float(x), ".8g") for x in ratios))


if __name__ == "__main__":
    planes()
    columns()
    family()
