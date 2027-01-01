"""Evaluate both exceptional vectors directly and check the expansion of F."""
from itertools import combinations
from fractions import Fraction as Q
from math import prod
from random import Random


def values(Y, X):
    n = len(Y)
    assert sum(X) == sum(Y) == 0 and all(Y)
    def bracket(i, j):
        return X[i]*Y[j] - X[j]*Y[i]
    F = B = 0
    for i in range(n):
        rest = [j for j in range(n) if j != i]
        B += Y[i]**(n-2)*sum(bracket(i, j)**2 for j in rest)
        for j, k in combinations(rest, 2):
            F += (bracket(i, j)*bracket(i, k)*Y[i]
                  * prod(Y[l] for l in rest if l != j and l != k))
    r = [Q(x, y) for x, y in zip(X, Y)]
    rhs = (n*(n-1)*sum(x*x for x in X)
           - 2*(n-1)*sum(x*y for x, y in zip(X, Y))*sum(r)
           + (sum(r)**2-sum(t*t for t in r))*sum(y*y for y in Y))
    assert 2*F == rhs*prod(Y)
    return F, B


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    rng = Random(52566)
    def sample(k):
        a = [rng.randint(-9, 9) for _ in range(k-1)]
        return a + [-sum(a)]
    for n in range(7, 21):
        m = n-1
        Y = [1]*(n-2) + [-Q(n-2, 2)]*2
        F, _ = values(Y, [1, -1]+[0]*(n-2))
        assert F == prod(Y)*(n*(n-1)-sum(y*y for y in Y)) != 0
        for _ in range(4):
            X = [0] + sample(m)
            F, B = values([-m]+[1]*m, X)
            assert F == 0
            assert B == ((-m)**n+m*m+2*m)*sum(x*x for x in X) != 0
            Y = sample(n)
            while not all(Y):
                Y = sample(n)
            values(Y, sample(n))
    print("n=7 through 20: 14 nonvanishing, 56 top-line and 56 general evaluations passed.")
