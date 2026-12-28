"""Check signed determinant compression by exact monomial expansion."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def determinant_power(l, m):
    """det(I)^(m+1) times the first letter at j to the power m."""
    first = (m,)+(0,)*(l-1)
    result = {((0,)*l,)*l+(first,): 1}
    for _ in range(m+1):
        out = Counter()
        for perm in permutations(range(l)):
            s = (-1)**sum(i > j for i, j in combinations(perm, 2))
            for row, c in result.items():
                upd = tuple(tuple(v+(a == b) for b, v in enumerate(x))
                            for x, a in zip(row, perm))
                out[upd+(first,)] += s*c
        result = {w: c for w, c in out.items() if c}
    return result


def ratio(l, m):
    result = determinant_power(l, m)
    norm = sum(c*c*prod(factorial(v) for x in w for v in x)
               for w, c in result.items())
    value = 0
    # Swap i=0 and j=-1, then transfer once from j to i.
    for w, c in result.items():
        for a, r in enumerate(w[0]):
            if r == 0:
                continue
            row = list(w)
            row[0] = tuple(v+(a == b) for b, v in enumerate(w[-1]))
            row[-1] = tuple(v-(a == b) for b, v in enumerate(w[0]))
            if tuple(row) in result:
                value += r*c*result[tuple(row)]*prod(factorial(v) for x in row for v in x)
    return Fraction(value, norm)


def tails():
    n = 7
    checked = 0
    # For all tail degrees zero through three at the first four leaves
    # and three zeros, compare the pre-swap total on leaves.
    for v in product(range(4), repeat=n):
        for i in range(4):
            if v[i]:
                continue
            for j in range(4, n):
                w = list(v)
                w[i], w[j] = v[j], v[i]
                if v[j]:
                    assert sum(w[:4]) > sum(v[:4])
                else:
                    assert tuple(w) == v
                checked += 1
    return checked


if __name__ == "__main__":
    for l, top in [(2, 12), (3, 6), (4, 2), (5, 1)]:
        values = [ratio(l, m) for m in range(top+1)]
        assert all(x == Fraction(m+l, comb(m+l, l-1)) <= 1
                   for m, x in enumerate(values))
        print("slots", l, "ratios", *values)
    print("tail swaps", tails())
