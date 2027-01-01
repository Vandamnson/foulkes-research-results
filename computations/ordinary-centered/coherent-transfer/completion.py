"""Exact tensor identities from Incidence.md.

Use a monomial extra scalar factor and independent exterior basis
wedges. The short exchanges do not require a long-column projection.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from random import Random

assert __debug__


def wedge(x, I):
    if x in I:
        return (), 0
    return tuple(sorted((x,)+I)), (-1)**sum(y < x for y in I)


def replace(T, i, v):
    return T[:i]+(v,)+T[i+1:]


def derivative(M, j):
    return replace(M, j, M[j]-1)


def clean(A):
    return {I: x for I, x in A.items() if x}


def advance(T, j, P):
    out = Counter()
    for (M, W), a in T.items():
        for x in range(1, len(M)):
            if not M[x]:
                continue
            for i, I in enumerate(W):
                if 0 not in I:
                    continue
                assert I[0] == 0
                J, sign = wedge(x, I[1:])
                if sign:
                    out[derivative(M, x), replace(W, i, J)] += (
                        a * Fraction(M[x]*sign, j*(P+j)))
    return clean(out)


def exchanges(A, B, j, P, q):
    for i in range(q):
        out = Counter()
        for (M, W), a in A.items():
            J, sign = wedge(0, W[i])
            out[M, replace(W, i, J)] += a*sign*(P+j)
        for (M, W), a in B.items():
            for x in range(1, len(M)):
                if M[x]:
                    J, sign = wedge(x, W[i])
                    out[derivative(M, x), replace(W, i, J)] += a*sign*M[x]
        assert not any(out.values())


def trial(q, S, h, P, s, rng):
    r = len(S)
    d = P+h
    u = rng.randrange(s+1)
    M = (0, d, u, s-u)
    W = []
    for i in range(q):
        tail = [j for j in (2, 3) if rng.randrange(2)]
        if i not in S and not tail:
            tail = [2]
        W.append(((0, 1) if i in S else (0,))+tuple(tail))
    W = tuple(W)
    T = {(M, W): 1}
    b = q-r
    swapped = Counter()
    for j in range(q+2):
        if j:
            B = T
            T = advance(B, j, P)
            exchanges(T, B, j, P, q)
        for (L, A), a in T.items():
            assert sum(0 in I for I in A) == q-j
            assert L[1]+sum(1 in I for I in A) == d+r
            if b <= h:
                assert L[1] >= P+(h-b)
            if L[1] == P and b == h:
                assert P+j >= d
                if P+j == d:
                    sign = (-1)**sum(0 in I and 1 in I for I in A)
                    new = tuple(tuple(sorted(1-y if y < 2 else y for y in I))
                                for I in A)
                    swapped[(0, P+j)+L[2:], new] += a*sign
        if j == h:
            # The portion surviving top reduction in v has factor one
            # for each h-subset of the unmarked slots.
            expected = {}
            for slots in combinations([i for i in range(q) if i not in S], h):
                A = tuple((1,)+I[1:] if i in slots else I for i, I in enumerate(W))
                expected[(0, P)+M[2:], A] = 1
            assert {k:v for k,v in T.items() if k[0][1] <= P} == expected
    assert not T
    if b == h:
        assert clean(swapped) == {(M, W): (-1)**r}


if __name__ == "__main__":
    rng = Random(402)
    print("q trials swap-equalities removable")
    for q in range(2, 8):
        counts = [0, 0, 0]
        for r in range(2, q+1):
            for S in combinations(range(q), r):
                for h in range(min(q, 4)+1):
                    for s in range(3):
                        trial(q, S, h, s+4, s, rng)
                        counts[0] += 1
                        counts[1] += (q-r == h)
                        counts[2] += (q-r < h or (q-r == h and r%2 == 1))
        print(q, *counts)
