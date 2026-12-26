"""Padded moment and an exact regular realization with the same moment."""
from fractions import Fraction
from itertools import permutations
from collections import defaultdict


def diagonal(rows, d):
    m, n = [0]*d, []
    slots = set()
    for row in rows:
        n.append(sum(row.values()))
        assert all(a > 0 for a in row.values()) and slots.isdisjoint(row)
        slots.update(row)
        for x, w in row.items():
            for i, u in enumerate(x):
                m[i] += u*w
            for i, j in permutations(range(d), 2):
                if x[j]:
                    assert step(x, i, j) not in row
    return m, n


def step(x, i, j):
    return tuple(a+(l == i)-(l == j) for l, a in enumerate(x))


def infinitesimal_rank(rows, d):
    # Here each output position only receives input from a single monomial.
    # Divide that equation by its nonzero coefficient in the power basis.
    inputs = defaultdict(set)
    matrix = defaultdict(dict)
    for j, row in enumerate(rows):
        for x in row:
            for i, a in enumerate(x):
                if a:
                    for l in range(d):
                        dest = (j, step(x, l, i))
                        inputs[dest].add((j, x))
                        matrix[dest]["core", l, i] = a
            for l in range(len(rows)):
                dest = (l, x)
                inputs[dest].add((j, x))
                matrix[dest]["row", l, j] = 1
    assert all(len(s) == 1 for s in inputs.values())
    pivots = {}
    for row in matrix.values():
        while row:
            k = min(row)
            if k not in pivots:
                pivots[k] = {a: Fraction(b, row[k]) for a, b in row.items()}
                break
            z = row[k]
            for a, b in pivots[k].items():
                row[a] = row.get(a, 0)-b*z
            row = {a: b for a, b in row.items() if b}
    return len(pivots)


def example(q):
    # Dictionary entries are squared magnitudes in orthonormal bases.
    s = q+1
    h, l = s//2, s-s//2
    old = [{(q, 0): 1}, {(0, q): 1}]
    padded = [{(q, 0, 1): 1}, {(0, q, 1): 1}]
    regular = [{(s, 0, 0): Fraction(q-h, s), (0, s, 0): Fraction(q-l, s),
                (0, 0, s): Fraction(2, s)}, {(h, l, 0): 1}]
    assert diagonal(old, 2) == ([q, q], [1, 1])
    target = ([q, q, 2], [1, 1])
    assert diagonal(padded, 3) == diagonal(regular, 3) == target
    ranks = infinitesimal_rank(padded, 3), infinitesimal_rank(regular, 3)
    assert ranks == (10, 12), ranks
    return ranks


if __name__ == "__main__":
    for q in range(3, 503):
        ranks = example(q)
    print("old degree 3 through 502, moment matches", 500)
    print("infinitesimal ranks before, after, full effective dimension", *ranks, 12)
