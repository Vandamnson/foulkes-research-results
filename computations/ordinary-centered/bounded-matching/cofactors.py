"""Signed vector products for the two cofactor arguments."""
from itertools import combinations
from random import Random
from fractions import Fraction as F

rand = Random(32176)


def det(A):
    B = [[F(x) for x in r] for r in A]
    value = 1
    for i in range(len(B)):
        j = next((j for j in range(i, len(B)) if B[j][i]), None)
        if j is None:
            return 0
        if j != i:
            B[i], B[j] = B[j], B[i]
            value *= -1
        value *= B[i][i]
        for j in range(i+1, len(B)):
            c = B[j][i]/B[i][i]
            for s in range(i, len(B)):
                B[j][s] -= c*B[i][s]
    return value


for n in range(2, 8):
    slots = list(range(n+2))
    X = [[rand.randrange(-8, 9) for j in range(n)] for i in slots]
    def bracket(a, b):
        if a == b:
            return 0
        sign = (-1)**(a+b-1+int(a > b))
        return sign*det([X[j] for j in slots if j not in (a, b)])
    for u in slots:
        for t in range(n):
            assert sum(X[j][t]*bracket(u, j) for j in slots) == 0
    count = 0
    for i, j in combinations(slots, 2):
        A = [v for v in slots if v not in (i, j)]
        for s in A:
            cof = []
            for t in range(n):
                old = X[s]
                X[s] = [int(q == t) for q in range(n)]
                cof.append(bracket(i, j))
                X[s] = old
            for v in A:
                assert sum(x*y for x, y in zip(cof, X[v])) == (v == s)*bracket(i, j)
                count += 1
    print("height", n, "moves", n*(n+2), "selection entries", count)
