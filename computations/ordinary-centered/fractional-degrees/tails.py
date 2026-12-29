"""Rank-two tests for the quotient by every y_i^2, Section 6.3."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement


def multiply(edges):
    # Each monomial is specified by a set of y labels. Its x exponents
    # follow by subtracting those bits from the multidegree.
    out = {0: 1}
    for u, v in edges:
        temp = {}
        for bits, coeff in out.items():
            for j, sign in ((v, 1), (u, -1)):
                add = 1 << j
                if not bits & add:
                    key = bits | add
                    temp[key] = temp.get(key, 0) + sign * coeff
        out = {key: c for key, c in temp.items() if c}
    return out


def check(edges, n, poly):
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    k = len(edges)
    for mask in poly:
        assert mask.bit_count() == k
        assert sum(d - ((mask >> i) & 1) for i, d in enumerate(deg)) == k
    for t in range(2, 2 + max(deg)):
        N = sum(d >= t for d in deg)
        assert (t - 1) * N <= k


n = 6
pairs = list(combinations(range(n), 2))
for k in range(1, 7):
    tested = survived = 0
    for edges in combinations_with_replacement(pairs, k):
        tested += 1
        poly = multiply(edges)
        if poly:
            check(edges, n, poly)
            survived += 1
    print("order", k, "tested", tested, "survived", survived)

for t in range(2, 81):
    edges = [(0, 1)] * 2
    edges += [(i, 2 + (t - 2) * i + j) for i in (0, 1) for j in range(t - 2)]
    k = len(edges)
    assert k == 2 * (t - 1)
    poly = multiply(edges)
    assert poly == {(1 << k) - 1: -2}
    check(edges, k, poly)
    rho = Fraction(2, k)
    assert (t - 1) * rho == 1
    assert rho - Fraction(1, t) == Fraction(1, t * (t - 1))
print("sharp profiles and coefficients, thresholds 2 through 80")
