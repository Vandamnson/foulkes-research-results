"""Integer splitting and modular linear algebra for the two transfer checks."""
from collections import Counter
from functools import cache
from itertools import permutations, product
from math import comb, prod

assert __debug__


def partitions(n, weight, high=None):
    if not any(weight):
        yield ()
        return
    for row in ordered_rows(n, weight):
        if high is None or row <= high:
            for rest in partitions(n, tuple(a-b for a, b in zip(weight, row)), row):
                yield (row,) + rest


@cache
def ordered_rows(k, weight):
    if len(weight) == 1:
        return ((k,),) if 0 <= k <= weight[0] else ()
    return tuple((j,) + v for j in range(min(k, weight[0]) + 1)
                 for v in ordered_rows(k-j, weight[1:]))


@cache
def splits(row, capacities):
    if len(capacities) == 1:
        return (((row,), 1),)
    return tuple(((v,) + rest, coeff * prod(comb(m, t) for m, t in zip(row, v)))
                 for v in ordered_rows(capacities[0], row)
                 for rest, coeff in splits(tuple(m-t for m, t in zip(row, v)), capacities[1:]))


def interval(a, b):
    return tuple(tuple(max(0, min((i+1)*b, (j+1)*a) - max(i*b, j*a))
                       for j in range(b)) for i in range(a))


def apply(rows, mat):
    columns = tuple(tuple(i for i, m in enumerate(row) if m) for row in mat)
    caps = tuple(tuple(m for m in row if m) for row in mat)
    ncols = len(mat[0])
    ans = Counter()
    for order in sorted(set(permutations(rows))):
        for term in product(*(splits(row, cap) for row, cap in zip(order, caps))):
            out = [[0]*len(rows[0]) for _ in range(ncols)]
            for (pieces, _), indices in zip(term, columns):
                for j, v in zip(indices, pieces):
                    for i, x in enumerate(v):
                        out[j][i] += x
            ans[tuple(sorted(map(tuple, out), reverse=True))] += prod(t[1] for t in term)
    return ans


def rank(columns, prime):
    pivots = {}
    for col in columns:
        v = {k: c % prime for k, c in col.items() if c % prime}
        while v:
            pivot = max(v)
            if pivot not in pivots:
                inv = pow(v[pivot], -1, prime)
                pivots[pivot] = {k: c*inv % prime for k, c in v.items()}
                break
            factor = v[pivot]
            for k, c in pivots[pivot].items():
                value = (v.get(k, 0)-factor*c) % prime
                if value:
                    v[k] = value
                else:
                    v.pop(k, None)
    return len(pivots)
