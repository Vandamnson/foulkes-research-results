"""Exact full-support equations of Two.md in transverse type (q).

For the fixed pair z=0,i=1 the leading coefficient is a degree-q
polynomial on H_z invariant under permutations of the N outside points.
Use w^r times products of ordinary power sums on the centered outside
space, then polarize on q actual contractions of two-columns.
"""
from itertools import combinations, combinations_with_replacement
from math import prod, gcd


def partitions(s, upper):
    if not s:
        yield ()
    for d in range(min(s, upper), 0, -1):
        for p in partitions(s-d, d):
            yield (d,) + p


def insert(pivots, row):
    # Fraction-free row reduction over Q.
    for c in range(len(row)):
        a = row[c]
        if not a:
            continue
        if c not in pivots:
            g = gcd(*row)
            pivots[c] = tuple(x//g for x in row)
            break
        b = pivots[c]
        row = [b[c]*x-a*y for x, y in zip(row, b)]


def check(K, q):
    N = K+q-2
    n = N+2
    M = K-2
    basis = [(r, mu) for r in range(q+1)
             for mu in partitions(q-r, N) if 1 not in mu]
    raw = list(partitions(q, q))
    assert len(basis) == sum(len(p) <= N for p in raw)
    low = sum(len(mu)+(r > 0) <= M for r, mu in basis)
    zero = sum((not r and len(mu) > M) for r, mu in basis)
    odd = sum(M < len(p) < M+q and (len(p)-M) % 2
              and len(p)-p.count(1) >= M for p in raw)
    bound = low + zero + odd if K >= 3 else 1 + odd
    if K >= 3:
        # The terms in (6) lie outside the low piece on N-1 labels.
        first = sum(len(p) <= N-1 for p in raw)
        assert odd + low <= first
    else:
        assert bound <= sum(len(p) <= N-1 for p in raw)

    def wedge(e, z):
        i = 1-z
        a, b = e
        def coord(j):
            # n times ell_j on the contraction by ell_z.
            return (n*((z == a)*(j == b)-(z == b)*(j == a))
                    - (z == a)+(z == b) - (j == b)+(j == a))
        w = coord(i)
        x = tuple(N*coord(h)+w for h in range(2, n))
        assert sum(x) == 0 and coord(z) == 0
        return (N*w,) + x

    def polarize(edges, z):
        values = [wedge(e, z) for e in edges]
        out = [0]*len(basis)
        for count in range(1, q+1):
            for selected in combinations(values, count):
                w, *x = map(sum, zip(*selected))
                P = {d: sum(y**d for y in x) for d in range(2, q+1)}
                for j, (r, mu) in enumerate(basis):
                    out[j] += (-1)**(q-count) * w**r * prod(P[d] for d in mu)
        return out

    # Enumerate edge multisets. For fixed ordered edges, rename outside
    # labels in order of first appearance. Keeping even a subset of rows
    # would give an upper bound on the solution dimension.
    seen = set()
    pivots = {}
    for edges in combinations_with_replacement(combinations(range(n), 2), q):
        if len(set().union(*edges)) != n:
            continue
        table = {0: 0, 1: 1}
        key = tuple(tuple(table.setdefault(j, len(table)) for j in e) for e in edges)
        if key in seen:
            continue
        seen.add(key)
        row = [a+b for a,b in zip(polarize(key, 0), polarize(key, 1))]
        insert(pivots, row)
    ambiguity = q % 2
    dim = len(basis)-len(pivots)-ambiguity
    assert 0 <= dim <= bound
    print(K, q, len(basis), len(seen), len(pivots), ambiguity, dim, bound, flush=True)


if __name__ == '__main__':
    assert __debug__
    print("K q basis tests rank ambiguity quotient upper")
    for K, q in [(2,5),(2,6),(3,3),(3,4),(3,5),(4,4),(4,5),(5,5)]:
        check(K, q)
