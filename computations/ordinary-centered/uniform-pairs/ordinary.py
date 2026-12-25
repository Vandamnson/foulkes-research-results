"""Compare exact ordinary multiset counts and cycle characters, adapting wide-sites/ordinary.py."""
from functools import lru_cache
from itertools import permutations
from math import factorial
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "marked-factors"))
from comparison import ordinary


def partitions(n, cap):
    if n == 0:
        yield ()
    for j in range(min(n, cap), 0, -1):
        for p in partitions(n-j, j):
            yield (j,)+p


def cycles(a, b, lam):
    # h_a[h_b] = sum_{rho|-a} prod_j h_b(x^j) / z_rho.
    assert len(lam) == 3
    ans = 0
    for rho in partitions(a, a):
        z = 1
        for i in set(rho):
            n = rho.count(i)
            z *= i**n * factorial(n)

        @lru_cache(None)
        def coeff(h, s, t):
            if h == 0:
                return int(s == t == 0)
            if s+t > sum(rho[:h])*b:
                return 0
            j = rho[h-1]
            if h == 1:
                return int(s % j == t % j == 0)
            return sum(coeff(h-1, s-j*x, t-j*y)
                       for x in range(min(s//j, b)+1)
                       for y in range(min(t//j, b-x)+1))

        for p in permutations(range(3)):
            sg = (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
            ans += sg*(factorial(a)//z)*coeff(len(rho), lam[1]-1+p[1], lam[2]-2+p[2])
        coeff.cache_clear()
    assert ans % factorial(a) == 0
    return ans//factorial(a)


for r in (2, 3):
    a = r+3
    for g in (2, 4, 6):
        b = a+g
        d = r+g
        c = b+r-1
        assert not c % 2
        for E0 in (-1, 0, 2):
            J = a+r*(d-1)
            if E0 < 0:
                m, rem = divmod(J, 3)
                lam = tuple(c+m+(i < rem) for i in range(3))
            else:
                m = (J+E0)//2
                lam = (c+J+E0-m, c+m, c-E0)
            E = sum(max(0, c-x) for x in lam)
            h = sum(x > c for x in lam)
            assert sum(lam) == a*b and tuple(sorted(lam, reverse=True)) == lam
            assert E == max(E0, 0)
            S, T = ordinary(a, b, lam), ordinary(b, a, lam)
            assert S == cycles(a, b, lam) and T == cycles(b, a, lam)
            assert 0 <= S <= T
            print("a b r h E", a, b, r, h, E, "lambda", lam, "S T", S, T)
