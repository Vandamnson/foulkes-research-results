"""Wedge coproducts, trace projections and regular BWB sequences.

The first test works in the integer exterior basis. The second enumerates
a superset of the possible Koszul partitions at the permitted small ranks.
"""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement

assert __debug__


def sign(A, B):
    return (-1)**sum(i > j for i in A for j in B)


def complement(A, B):
    return tuple(x for x in A if x not in B)


@cache
def split(A, k):
    out = []
    for U in combinations(A, k):
        V = complement(A, U)
        out.append((U, V, sign(U, V)))
    return out


def traceless(O, A, x):
    # (q-m+1) times the orthogonal projection in Adjoint.md.
    if x is None:
        return {(A, x): 1}
    v = Counter({(A, x): len(O)-len(A)+1})
    if x in A:
        tail = complement(A, (x,))
        for y in complement(O, tail):
            B = tuple(sorted((y,)+tail))
            v[B, y] -= sign((x,), tail) * sign((y,), tail)
    return {p: c for p, c in v.items() if c}


def adjoint(q):
    O = tuple(range(q))
    tests = 0
    for m in range(1, q+1):
        for k in range(1, m+1):
            for A in combinations(O, m):
                for x in (None,)+O:
                    F = traceless(O, A, x)
                    trace, lhs, rhs = Counter(), Counter(), Counter()
                    for (B, y), c in F.items():
                        # Contract into the first k after the coproduct.
                        for U, V, a in split(B, k):
                            if y in U:
                                W = complement(U, (y,))
                                trace[W, V] += a*c*sign((y,), W)
                            for t in range(1, k+1):
                                for I, W, b in split(U, t):
                                    lhs[I, W, V, y] += c*a*b
                        # Contract first into the original form. The
                        # complement calculation checks the Hodge sign.
                        for t in range(1, k+1):
                            for I, W, a in split(B, t):
                                C = complement(O, B)
                                assert a == sign(C, B)*sign(C, I)*sign(sorted(C+I), W)
                                for U, V, b in split(W, k-t):
                                    rhs[I, U, V, y] += c*a*b
                    assert not any(trace.values())
                    assert lhs == rhs
                    tests += 1
    return tests


def cohomology(k, Q):
    # s is maximal subject to 1+s+3k < Q. Use only the weight count
    # and the available cohomological degree, with no bound from D.
    s = Q-2-3*k
    assert s >= 0
    H = 3*(Q-1)-1
    total = regular = 0
    for rev in combinations_with_replacement(range(H+1), k):
        lam = rev[::-1]
        left = tuple(Q+i+1-x for i, x in enumerate(lam))
        for b in (0, 1):
            total += 1
            right = tuple(range(1, Q)) + (-b,)
            if set(left).intersection(right):
                continue
            regular += 1
            degree = sum(x < y for x in left for y in right)
            j = degree+1
            if degree and j <= H:
                assert j > 1+s+sum(lam[2:]) or lam[0] > j
    return total, regular

if __name__ == "__main__":
    print("q, trace and contraction tests")
    for q in range(2, 8):
        print(q, adjoint(q))
    print("k Q total regular")
    for k in range(1, 5):
        for Q in (3*k+2, 3*k+4):
            print(k, Q, *cohomology(k, Q))
