"""Compute the four ternary highest weights at fourth and fifth outer powers."""
from collections import Counter
from math import comb
from itertools import combinations_with_replacement, permutations


def sign(pi):
    return (-1)**sum(i > j for k, i in enumerate(pi) for j in pi[k+1:])


def powers(p):
    return [(i, j, p-i-j) for i in range(p+1) for j in range(p-i+1)]


def weight_counts(n, p):
    return Counter(tuple(map(sum, zip(*w))) for w in combinations_with_replacement(powers(p), n))


def schur(weights, shape):
    return [sign(pi)*weights[tuple(x+pi[i]-i for i, x in enumerate(shape))]
            for pi in permutations(range(3))]


def differences(shape):
    return shape[0]-shape[1], shape[1]-shape[2]


def parities(n):
    weights = weight_counts(n, 4)
    assert sum(weights.values()) == comb(n+14, n)
    codes = set()
    for b, c in [(0, 0), (3, 0), (4, 1), (5, 1)]:
        shape = (4*n-b-c, b, c)
        terms = schur(weights, shape)
        assert sum(terms) > 0
        u, v = differences(shape)
        codes.add((u % 2, v % 2))
        print("n", n, "weight", shape, "signed terms", *terms,
              "sum", sum(terms), "parity", u % 2, v % 2)
    assert len(codes) == 4


if __name__ == "__main__":
    parities(4)
    parities(5)
