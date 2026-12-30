"""Check the common quotient and polarized binary leaf formulas."""
from fractions import Fraction as F
from itertools import permutations
from random import Random
from math import factorial, prod

rand = Random(1704)


def vector(d):
    return [F(rand.randrange(-4, 5)) for _ in range(d)]


def det(rows):
    A = [row[:] for row in rows]
    value = F(1)
    for j in range(len(A)):
        t = next((i for i in range(j, len(A)) if A[i][j]), None)
        if t is None:
            return 0
        if j != t:
            value *= -1
            A[j], A[t] = A[t], A[j]
        value *= A[j][j]
        for i in range(j+1, len(A)):
            c = A[i][j]/A[j][j]
            for h in range(j, len(A)):
                A[i][h] -= c*A[j][h]
    return value


trials = 0
for g in range(3, 7):
    for r in range(1, 6):
        n = g+r
        for _ in range(12):
            W = [vector(g)+[F(i == j) for i in range(r-1)]+vector(1) for j in range(r-1)]
            C = [vector(n) for j in range(g+1)]
            reduced = []
            for row in C:
                reduced.append([row[i]-sum(w[i]*row[g+j] for j, w in enumerate(W))
                                for i in list(range(g))+[-1]])
            assert det(W+C) == (-1)**(g*(r-1))*det(reduced)
            trials += 1
print("common quotient tests", trials)


def bracket(x, y):
    return x[0]*y[1]-x[1]*y[0]


def polar(X, Y):
    # Polarize all frame positions of the product with common argument.
    n = len(X)
    total = F(0)
    for mask in range(1, 1 << n):
        v = [sum(x[j] for i, x in enumerate(X) if (1 << i) & mask) for j in range(2)]
        total += (-1)**(n-mask.bit_count())*prod(bracket(v, y) for y in Y)
    return total/factorial(n)


for n in range(2, 7):
    for _ in range(8):
        centers = [vector(2) for i in range(n-1)]
        X = centers+[centers[0]]
        Y = [vector(2) for i in range(n)]
        symmetric = sum(prod(bracket(x, y) for x, y in zip(X, perm))
                        for perm in permutations(Y))/factorial(n)
        assert polar(X, Y) == symmetric
        assert polar(Y, X) == (-1)**n*symmetric
        assert polar(X, [Y[0]]*n) == prod(bracket(x, Y[0]) for x in X)
    print("binary leaf polarization with a repeated center, length", n, "passed")
