"""Check the cut formula, weight counts and the independence on a sum-zero block."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "two-deficits"))
from recovery import rank


def measure(alpha, s):
    p = s-1
    direct = min(u**p+sum(alpha[u:]) for u in range(len(alpha)+1))
    cost = sum(min(x, i**p-(i-1)**p) for i, x in enumerate(alpha, 1))
    assert len(alpha) <= direct == cost <= len(alpha)**p
    return cost


tested = 0
for s in range(2, 7):
    for n in range(9):
        for a in combinations_with_replacement(range(1, 9), n):
            measure(a[::-1], s)
            tested += 1
print("cut formula", tested)


def columns(r, m, j):
    # Eliminate the last of r+2 variables from a sum-zero block.
    n = r+1
    for I in combinations(range(n+1), j):
        base = tuple(m*int(i in I) for i in range(n))
        if n not in I:
            yield {base: 1}
        else:
            col = Counter()
            for word in combinations_with_replacement(range(n), m):
                v = tuple(word.count(i) for i in range(n))
                coef = factorial(m)
                for c in v:
                    coef //= factorial(c)
                col[tuple(i+k for i, k in zip(base, v))] += (-1)**m*coef
            yield col


for r in range(2, 7):
    for m, j in product((2, 3, 4), range(r+1)):
        assert rank(columns(r, m, j)) == comb(r+2, j)
    assert rank(columns(r, 1, 1)) == r+1
    print("block rank r", r, "all degrees through", r, "powers 2,3,4 full, power 1 deficient")


def example(a, r, g, e, v):
    assert (a+g+e) % 2
    p = int(g == 1 and e == 0)
    n = a-p
    s = r-e
    m = g+e+p
    N = n-r
    u = 1
    while comb(u+s-1, s) < N-v:
        u += 1
    L = u+v
    assert n >= r*(r+2)*L
    # The closed-form cut is tested above. Here the chosen cut needs
    # only the count v of the remaining one-box excesses.
    cost = u**(s-1)+v
    assert N*s+r*(s+m) == s*a+r*(g+e)
    assert L <= cost <= L**(s-1)
    print("r g e a", r, g, e, a, "u L", u, L, "cut", cost, "simple power", L**(s-1))


for r, g, e in [(3, 1, 0), (3, 1, 1), (4, 1, 0), (5, 2, 1), (6, 1, 2)]:
    example(10**6+int((g+e) % 2 == 0), r, g, e, 5000)


tested = 0
for r in range(2, 9):
    for g, e in product(range(1, 5), range(r-1)):
        for p, extra, E, delta in product(range(1+(1 if not e else 5)), range(1, 6),
                                         range(4), range(5)):
            h = extra+p+g+e
            N = r*h+E-delta-e*p
            assert N >= 0
            assert N+e*p+delta == r*h+E
            assert N+g*extra+(g+p)*(e+g)+delta == (r+g)*h+E
            if e == 0 and g == p == 1:
                assert delta+N-extra*r == 2*r+E
            tested += 1
print("coefficient degree identities", tested)
