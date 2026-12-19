"""Full ordinary multiplicities with two rows in the tail.

Compute monomial weights using Gaussian polynomials for the unmarked
sites and for each group with a common positive number of marks.
"""
from collections import Counter
from functools import cache
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'sum-bound'))
from characters import orbits, normal, partitions
from choices import estimate


@cache
def rectangle(n, m, limit):
    # Gaussian polynomial [n+m choose n]_q truncated after q^limit.
    if m < n:
        return rectangle(m, n, limit)
    z = [1]+[0]*min(limit, n*m)
    for i in range(1, min(n, limit)+1):
        for j in range(len(z)-1, m+i-1, -1):
            z[j] -= z[j-m-i]
        for j in range(i, len(z)):
            z[j] += z[j-i]
    assert min(z) >= 0
    return tuple(z)


def multiply(f, g, limit):
    v = [0]*min(len(f)+len(g)-1, limit+1)
    for i, x in enumerate(f):
        for j in range(min(len(g), len(v)-i)):
            v[i+j] += x*g[j]
    return v


@cache
def weight(n, m, r, p):
    if min(r, p) < 0 or n*m < r+p:
        return 0
    if p > r:
        return weight(n, m, p, r)
    total = 0
    for pi in partitions(p, n, m):
        z = rectangle(n-len(pi), m, r)
        for j, u in Counter(pi).items():
            z = multiply(z, rectangle(u, m-j, r), r)
        if len(z) > r:
            total += z[r]
    return total


def mult(n, m, d, p):
    lam = (n*m-d, d-p, p)
    assert lam[0] >= lam[1] >= lam[2]
    result = 0
    for perm in permutations(range(3)):
        sign = (-1)**sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])
        u = tuple(t-i+perm[i] for i, t in enumerate(lam))
        if min(u) >= 0:
            result += sign*weight(n, m, u[1], u[2])
    return result


if __name__ == '__main__':
    checks = 0
    for a, b in [(3, 5), (5, 3), (5, 9), (9, 5)]:
        for x in range(12):
            for y in range(x+1):
                expected = sum(orbits(normal((x, y)), 1, b)[:a+1])
                assert weight(a, b, x, y) == expected
                checks += 1
    print('independent orbit weight checks', checks)
    for a, b, d, p in [(98, 206, 306, 2), (98, 206, 306, 5),
                       (240, 600, 952, 2), (500, 2000, 3492, 2)]:
        A, J = estimate(a, b, d)
        assert A >= 4*J
        s = mult(a, b, d, p)
        t = mult(b, a, d, p)
        assert t >= s > 0
        print('a b tail', a, b, (d-p, p), 'source', s, 'target', t)
