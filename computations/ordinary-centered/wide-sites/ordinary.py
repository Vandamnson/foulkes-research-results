"""Compare exact ordinary multiset counts with cycle characters in several gaps."""
from functools import lru_cache
from itertools import permutations
from math import factorial, log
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


for a in (5, 6):
    r = a-3
    for g in (1, 3, 5):
        b = a+g
        d = r+g
        c = b+r-1
        assert c % 2
        for E in (0, 1, 3):
            J = a+r*(d-1)+E
            v = J//2
            lam = c+J-v, c+v, c-E
            assert sum(lam) == a*b
            S, T = ordinary(a, b, lam), ordinary(b, a, lam)
            assert S == cycles(a, b, lam) and T == cycles(b, a, lam)
            assert 0 <= S <= T
            print("a b r E", a, b, r, E, "lambda", lam, "S T", S, T)


for a in (101, 1003, 10**4, 10**5, 10**6, 10**7):
    g = int(log(a))
    g += (a+g) % 2
    d = g+2
    c = a+g+1
    base = max(4, a//50)
    E = next(e for e in range(base, base+12) if e % 4 == (a+2*d-2+e) % 3 == 0)
    m = (a+2*d-2+E)//3
    assert a >= d+7*E//2+56 and m <= a-3
    assert m*(c+3)+(a-3-m)*c+c-E == a*(a+g)
    print("positivity hypotheses only, a g E m", a, g, E, m)
