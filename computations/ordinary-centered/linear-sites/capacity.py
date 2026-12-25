"""Check the available copies, dimension exponents and three translation matrices."""
from math import comb
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "two-deficits"))
from recovery import rank


def G(t):
    return comb(2*t-2, t-1)


def D(t):
    return comb(2*t-1, t)


def B(t):
    return comb(2*t, t+1)


def capacities(r, d, k):
    g = d-r
    return (D(d)-k-D(r), k*(G(d)-G(r))-d,
            comb(k, 2)*(B(d)-B(r))-k*d-(G(d)-g),
            k*(B(d)-B(r))-d, comb(k, 2)*(D(d)-D(r))-k,
            k*(D(d)-D(r))-1, G(d)-g-G(r),
            k*(D(d)-k)-(d*d-1)-k*(D(r)-1))


def matrices(t, k):
    # Tensor entries indexed by monomials. First form Fermat, second
    # the product, then distinct mixed monomials.
    mon = list(combinations_with_replacement(range(t), t))
    u = [{(i,)*t: 1 for i in range(t)}, {tuple(range(t)): 1}]
    u.extend({x: 1} for x in mon if len(set(x)) > 1 and x != tuple(range(t)))
    u = u[:k]
    assert len(u) == k

    def column(i, a):
        values = {}
        for j, f in enumerate(u):
            if i == j:
                continue
            for x in f:
                key = min(i, j), max(i, j), tuple(sorted(x+a))
                values[key] = 1 if i < j else -1
        return values

    def replaces(a):
        values = {}
        for i, f in enumerate(u):
            for x in f:
                if a in x:
                    y = list(x)
                    y.remove(a)
                    values[i, tuple(y)] = x.count(a)
        return values

    ranks = (rank(column(i, (a,)) for i, a in product(range(k), range(t))),
             rank(replaces(a) for a in range(t)), rank(column(i, ()) for i in range(k)))
    assert ranks == (k*t, t, k)
    print("dimension k", t, k, "ranks B A C", *ranks)


for r in range(2, 6):
    for g in (1, 2, 3):
        rows = [capacities(r, r+g, k) for k in range(2, D(r)+1)]
        minima = tuple(min(v) for v in zip(*rows))
        assert min(minima[:-1]) >= 0 and minima[-1] >= 4
        print("r g", r, g, "minimum margins and gain", minima)

for t in range(3, 61):
    for r in range(2, t):
        for k in (2, D(r)):
            vals = capacities(r, t, k)
            assert min(vals[:-1]) >= 0 and vals[-1] >= 4
    if t >= 4:
        assert B(t)-B(t-1) >= G(t)+2*t
        assert 2*(D(t)-D(t-1)-1) >= t*t+3
        assert D(t-1)*(D(t)-2*D(t-1)+1) >= t*t+3
print("endpoint tests through d=60 passed")
for t, k in [(3, 2), (3, 3), (4, 2), (4, 10), (5, 12), (6, 20)]:
    matrices(t, k)
