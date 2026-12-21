"""Balanced paths, changing orientation and endpoint reweighting."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"limiting-shape"))
from branch import children, dimension, parts, weight
from selection import variance


def dual(x, c):
    return tuple(c-v for v in reversed(x))


def next_level(paths, degree=None):
    result = Counter()
    for x, count in paths.items():
        for y in children(x):
            if degree is None or sum(y) == degree*len(y):
                result[y] += count
    return result


@cache
def tails(a, d):
    # Number of balanced lifts, keeping the entire sequence of tails.
    if len(a) == 1:
        return 1
    m = len(a)-1
    ret = 0
    for u in children(a[1:]):
        b = (m*d-sum(u),)+u
        if all(x >= y >= z for x, y, z in zip(a, b, a[1:])):
            ret += tails(b, d)
    return ret


def audit(a, d, levels):
    D, K, c = dimension(a), weight(a, d), a[0]
    rev = dual(a, c)
    assert dimension(rev) == D and weight(rev, c-d) == K
    assert variance(a)*D == sum(dimension(y)*variance(y) for y in children(a))
    assert 1 <= tails(a, d) == K == tails(rev, c-d)
    assert K <= min(dimension(a[1:]), dimension(rev[1:]))
    A = B = Counter({a: 1})
    M = Counter({rev: 1})
    for _ in range(levels):
        A = next_level(A)
        B = next_level(B, d)
        M = next_level(M, c-d)
        assert M == Counter({dual(x, c): n for x, n in B.items()})
    assert sum(n*dimension(x) for x, n in A.items()) == D
    assert sum(n*weight(x, d) for x, n in B.items()) == K
    for x, n in B.items():
        likelihood = F(n*weight(x, d)*D, A[x]*dimension(x)*K)
        assert likelihood <= F(D, K)
    return len(B), len(A)-len(B)


if __name__ == "__main__":
    labels = endpoints = excluded = repeated = reversed_degree_zero = 0
    for n in range(3, 9):
        for d in range(1, 16//n+1):
            for a in parts(n*d, n, n*d):
                steps = min(n-2, 3)
                unique, discarded = audit(a, d, steps)
                endpoints += unique
                excluded += discarded
                labels += 1
                repeated += steps >= 2
                reversed_degree_zero += a[0] == d
    assert min(repeated, reversed_degree_zero, excluded) > 0
    print("Labels, multi-step tests, zero complementary degrees:",
          labels, repeated, reversed_degree_zero)
    print("Balanced endpoints, excluded ordinary endpoints:", endpoints, excluded)
