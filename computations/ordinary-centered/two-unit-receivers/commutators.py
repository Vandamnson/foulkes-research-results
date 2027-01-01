#!/usr/bin/env python3
"""Independent integral differential identities for the two donor lemmas."""

from itertools import combinations
from math import comb
from collections import Counter


def plus(f, g, c=1):
    h = Counter(f)
    for w, a in g.items():
        h[w] += c*a
    return {w: a for w, a in h.items() if a}


def deriv(f, i):
    out = {}
    for w, c in f.items():
        if w[i]:
            z = list(w)
            z[i] -= 1
            out[tuple(z)] = c*w[i]
    return out


def mult(f, i):
    out = {}
    for w, c in f.items():
        z = list(w)
        z[i] += 1
        out[tuple(z)] = c
    return out


def move(f, i, j, rank=2):
    out = {}
    for r in range(rank):
        out = plus(out, mult(deriv(f, rank*j+r), rank*i+r))
    return out


def op_checks(k, f):
    p = k
    def D(f, star=False):
        out = {}
        for i in range(k):
            a, b = (i, p) if star else (p, i)
            out = plus(out, move(move(f, a, b), a, b))
        return out

    def A(f, i, j):
        return plus(move(f, i, j), move(f, p, p), -int(i == j))

    lhs = plus(D(D(f), True), D(D(f, True)), -1)
    rhs = {}
    for i in range(k):
        v = move(f, i, p)
        h = plus(move(D(f), i, p), D(v), -1)
        w = {}
        for j in range(k):
            w = plus(w, move(plus(A(f, i, j), f, -int(i == j)), p, j), 2)
            rhs = plus(rhs, move(plus(A(v, i, j), v, -2*int(i == j)), p, j), 4)
            rhs = plus(rhs, A(A(f, i, j), i, j), 2)
        rhs = plus(rhs, A(f, i, i), -2)
        assert h == w
    assert lhs == rhs
    return k+1


def compositions(n, k):
    for u in combinations(range(n+k-1), k-1):
        t = (-1,)+u+(n+k-1,)
        yield tuple(b-a-1 for a,b in zip(t,t[1:]))


def weighted_derivatives():
    # Each site has y (even coordinate) and W (odd coordinate).
    def subtract(f, Ls):
        for i, l in enumerate(Ls):
            for _ in range(l):
                f = deriv(f, 2*i)
        return f

    def raise_op(f):
        out = {}
        for i in range(3):
            out = plus(out, mult(deriv(f, 2*i+1), 2*i))
        return out

    count = 0
    for w in compositions(8, 6):
        f = {w: 1}
        for Ls in ((1, 1, 1), (2, 2, 0), (3, 0, 3)):
            lhs = plus(raise_op(subtract(f, Ls)), subtract(raise_op(f), Ls), -1)
            rhs = {}
            for i,l in enumerate(Ls):
                if not l:
                    continue
                smaller = list(Ls)
                smaller[i] -= 1
                rhs = plus(rhs, deriv(subtract(f, smaller), 2*i+1), -l)
            assert lhs == rhs
            count += 1
    return count


def normalizations():
    # Multiply the square of the derivative coefficient in the commutator
    # by L! binom(T', L) and compare before division by binom(T', L).
    from math import factorial as fac
    count = 0
    for l in range(1, 14):
        for t in range(l-1, 44):
            raw = l*l*fac(t)//fac(t-l+1)
            assert raw == fac(l)*l*comb(t, l-1)
            if t >= l:
                assert raw*(t-l+1) == l*l*(fac(t)//fac(t-l))
            count += 1
    return count


if __name__ == "__main__":
    n = sum(op_checks(k, {w: 1}) for k, N in ((1, 6), (2, 5), (3, 4))
            for degree in range(N+1) for w in compositions(degree, 2*k+2))
    print("positive-transfer commutators", n)
    print("derivative commutators", weighted_derivatives())
    print("factorial identities", normalizations())
