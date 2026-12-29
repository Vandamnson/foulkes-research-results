"""Evaluate powers of maximal minors and check the rectangular rank modulo 1009."""
from fractions import Fraction
from math import prod
from random import Random

P = 1009
rng = Random(4217)


def dimension(n, r, b):
    return prod(Fraction(n + j - i, r + b - i - j - 1)
                for i in range(r) for j in range(b))


def matrix(n, r):
    return [[rng.randrange(P) for _ in range(r)] for _ in range(n)]


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * c * determinant([row[:j] + row[j+1:] for row in a[1:]])
               for j, c in enumerate(a[0])) % P


def rank(rows):
    pivots = {}
    for v in rows:
        for i, c in enumerate(v):
            if not c:
                continue
            if i not in pivots:
                inv = pow(c, -1, P)
                pivots[i] = [inv * x % P for x in v]
                break
            for j in range(i, len(v)):
                v[j] = (v[j] - c * pivots[i][j]) % P
    return len(pivots)


def check(r, n, b):
    dim = dimension(n, r, b)
    assert dim.denominator == 1
    size = int(dim) + 4
    choices = [matrix(n, r) for _ in range(size)]
    rows = []
    for _ in range(size):
        x = matrix(r, n)
        row = []
        for d in choices:
            xd = [[sum(u*v for u, v in zip(line, col)) for col in zip(*d)]
                  for line in x]
            row.append(pow(determinant(xd), b, P))
        rows.append(row)
    result = rank(rows)
    print(r, n, b, dim, result)
    assert result == dim


if __name__ == '__main__':
    print("rows columns exponent rectangular_dimension rank_mod_1009")
    for r in (2, 3, 4):
        for n in (r+1, r+2):
            for b in range(1, 5):
                if dimension(n, r, b) <= 110:
                    check(r, n, b)
