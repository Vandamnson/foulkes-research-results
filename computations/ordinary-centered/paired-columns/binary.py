"""Exact binary cubic differences and the two parity formulas for the source."""
from collections import Counter
from itertools import combinations, permutations
from math import prod


assert __debug__


def H(v):
    return sum((v-3*y) % 2 == 0 for y in range(v//3+1))


def binary():
    # Multiply geometric series for the four monomials.
    limit = 200
    table = [Counter() for _ in range(limit+1)]
    table[0][0] = 1
    for i in range(4):
        for j in range(1, limit+1):
            for k, dim in table[j-1].items():
                table[j][k+i] += dim
    checks = zeros = bounded = 0
    for l in range(1, limit+1):
        for s in range(3*l//2+1):
            difference = table[l][s] - table[l][s-1]
            assert difference == H(s) - sum(H(s-l-i) for i in (1, 2, 3))
            checks += 1
            zeros += difference == 0
            if l >= 60 and 9*l <= 10*s <= 11*l:
                assert 12*difference >= l
                bounded += 1
    print("binary differences", checks, "zeros", zeros, "near center", bounded)


def det(a):
    return sum((-1)**sum(pi[i] > pi[j] for i, j in combinations(range(len(a)), 2))
               * prod(row[j] for row, j in zip(a, pi))
               for pi in permutations(range(len(a))))


def check_alternant():
    tests = 0
    for r in range(1, 7):
        for x in combinations(range(-3, 6), r):
            left = det([[u**(r-j) + (-1)**(j-1)*u**(r+j) for j in range(1, r+1)]
                        for u in x])
            right = prod(u-v for u, v in combinations(x, 2))
            right *= prod(1+u*v for i, u in enumerate(x) for v in x[i:])
            assert left == right
            tests += 1
        weights = set()
        for k in range(r+1):
            for big in combinations(range(1, r+1), k):
                powers = [r+j if j in big else r-j for j in range(1, r+1)]
                flips = sum(powers[i] < powers[j] for i, j in combinations(range(r), 2))
                assert (flips+sum(j-1 for j in big)) % 2 == 0
                weights.add(tuple(sorted(powers)))
        assert len(weights) == 2**r
    print("exterior alternant evaluations", tests)


if __name__ == "__main__":
    binary()
    check_alternant()
