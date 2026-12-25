"""Symmetric mixed-character recurrence against ordinary weight enumeration."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base / "marked-factors"))
from comparison import ordinary
from counts import reductions, multiply, weyl


@lru_cache(None)
def symmetric(n, a, b, g):
    assert sum(a)-sum(b) == g*n
    if n == 0:
        return int(sum(a) == 0)
    if n == 1:
        return 1
    ans = 0
    for j in range(1, n+1):
        left, right = reductions(a, j), reductions(b, j)
        for k, A in left.items():
            for u, s in A:
                for v, t in right.get(k-g, ()):
                    ans += s*t*symmetric(n-j, u, v, g)
    assert ans % n == 0
    return ans//n


def mixed(n, y, x, g):
    weights = Counter({(a, b): c*d for a, c in weyl(y) for b, d in weyl(x)})
    terms = multiply(weights, len(y), len(x))
    return sum(c*symmetric(n, a, b, g) for a, b, c in terms)


def check(a, b, r, parts):
    c = b+r-1
    lam = parts+(0,)*(a-len(parts))
    assert sum(lam) == a*b and not c % 2 and lam[a-r] < c
    assert lam == tuple(sorted(lam, reverse=True))
    x = tuple(n-c for n in lam if n > c)
    y = tuple(c-n for n in reversed(lam) if n < c)
    H = len(x)
    E = sum(max(0, c-n) for n in lam[:a-r])
    S, T = ordinary(a, b, parts), ordinary(b, a, parts)
    assert S == mixed(a, y, x, r-1)
    assert T == mixed(b, (c,)*(b-a)+y, x, b-a+r-1)
    assert 0 <= S <= T
    assert not S or 2*H <= a+r*(b-a+r-1)+2*E+{2: 3, 3: 10}[r]
    print("a b r h E", a, b, r, H, E, "lambda", parts, "S T", S, T)
    symmetric.cache_clear()
    reductions.cache_clear()


if __name__ == "__main__":
    for parts in [(8, 8, 2, 2), (8, 8, 3, 1), (9, 7, 3, 1),
                  (9, 8, 2, 1), (9, 6, 3, 2), (8, 5, 4, 3)]:
        check(4, 5, 2, parts)
    for parts in [(9, 9, 9, 4, 4), (10, 10, 8, 4, 3), (10, 10, 7, 5, 3)]:
        check(5, 7, 2, parts)
    for parts in [(11, 11, 4, 3, 1), (11, 10, 5, 2, 2), (10, 10, 4, 4, 2)]:
        check(5, 6, 3, parts)
