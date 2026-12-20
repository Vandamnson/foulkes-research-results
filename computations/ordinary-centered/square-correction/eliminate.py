"""Exact elimination and nullspaces on rows with rational entries."""
from fractions import Fraction as Q


def null(rows, n):
    pivots = {}
    for r in rows:
        assert len(r) == n
        v = list(map(Q, r))
        for i in range(n):
            if not v[i]:
                continue
            if i in pivots:
                w = pivots[i]
                c = v[i]
                v[i:] = [x-c*y for x, y in zip(v[i:], w[i:])]
            else:
                pivots[i] = [x/v[i] for x in v]
                break
    basis = []
    for j in range(n):
        if j in pivots:
            continue
        b = [Q(i == j) for i in range(n)]
        for i in sorted(pivots, reverse=True):
            b[i] = -sum(v*x for v, x in zip(pivots[i][i+1:], b[i+1:]))
        basis.append(b)
    return basis


def rank(rows):
    return len(rows[0])-len(null(rows, len(rows[0]))) if rows else 0


def dot(v, w):
    assert len(v) == len(w)
    return sum(x*y for x, y in zip(v, w))


def lin(cs, rows, n):
    assert len(cs) == len(rows)
    return [dot(cs, r) for r in zip(*rows)] if rows else [Q(0)]*n
