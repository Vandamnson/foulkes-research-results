"""Eigenspace cuts and the balanced planes in core dimension three."""
from itertools import permutations, combinations
from math import comb
from collections import Counter

for d in range(3, 100):
    cap = sum(comb(2*d-j-2, d-3)*((j+1)//2) for j in range(d+2))
    assert 2*cap >= comb(2*d-1, d)
    assert cap == 6 if d == 3 else cap > d*d-d
print("string estimates in dimensions 3 through 99")


def parts(n, h):
    if n == 0:
        yield ()
    for i in range(min(n, h), 0, -1):
        for p in parts(n-i, i):
            yield (i,)+p


count = 0
for n in range(2, 25):
    for p in parts(n, n):
        # Maximize the dimension at each m over allocations to the classes.
        best = {0: 0}
        for h in p:
            out = {}
            for j, s in best.items():
                for t in range(h+1):
                    out[j+t] = max(out.get(j+t, -1), s+t*(h-t))
            best = out
        for m in range(1, n):
            assert m*(n-m)-best[m] >= n-max(p)
            count += 1
print(count, "multipartite cut lower bounds")


def rank(matrix):
    from fractions import Fraction
    basis = {}
    for row in matrix:
        r = list(map(Fraction, row))
        for i in sorted(basis):
            r = [a-r[i]*b for a, b in zip(r, basis[i])]
        for j, h in enumerate(r):
            if h:
                basis[j] = [x/h for x in r]
                break
    return len(basis)


def orbit(a):
    return [a[i:]+a[:i] for i in range(3)]


mon = sorted({(i, j, 4-i-j) for i in range(5) for j in range(5-i)})
space = []
for dim, a in [(3, (4, 0, 0)), (6, (2, 2, 0)), (10, (2, 1, 1))]:
    space += [{u: 1} for u in orbit(a)]
    if dim == 10:
        space.append({u: 1 for u in orbit((3, 1, 0))})
    assert len(space) == dim
    wt = [0, 0, 0]
    for v in space:
        assert all(sum(abs(x-y) for x, y in zip(b, c)) > 2 for b, c in combinations(v, 2))
        for b in v:
            for i in range(3):
                wt[i] += 3*b[i]//len(v)
    assert len(set(wt)) == 1
    tangents = []
    for i, j in combinations(range(3), 2):
        u = tuple(3*(k == i)+(k == j) for k in range(3))
        v = tuple((k == i)+3*(k == j) for k in range(3))
        tangents.append({u: 1, v: -1})
    assert rank([[v.get(b, 0) for b in mon] for v in space+tangents]) == dim+3
    print("plane dimension", dim, "three independent skew directions modulo the plane")
