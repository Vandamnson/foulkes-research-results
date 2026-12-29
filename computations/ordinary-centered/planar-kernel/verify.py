"""Rebuild the finite planar certificate directly from the graphs.

Use Python 3.10+ with assertions enabled. No packages or input files
are needed. The leaf counts below select the 832 triangle pivots of the
companion certificate. Only graph data are stored, never row coefficients.
The labels, coordinates, split relations and elimination are rebuilt here.

By default the program compares all selected equations with certificate.py
in this directory. Use --standalone to rebuild the ranks independently.
"""
import sys
from collections import Counter
from functools import cache
from itertools import product
from math import comb, isqrt, prod

PRIMES = (1_000_003, 1_000_033)

# At b=6,8 the common root is b-1. An edge ij denotes the triangle
# [w_i - w_root, w_j - w_root] in zero-based non-root labels.
SMALL = {
    6: ("34 02 34 23 23 14", "03 03 12 02 14 14"),
    8: ("16 16 04 25 03 05 16 01",
        "06 45 35 56 24 14 16 45",
        "05 14 46 03 02 06 04 01",
        "24 02 34 15 03 35 46 25",
        "23 56 12 45 03 05 25 04"),
}

# For b>=10 add the following edges to four copies of 01 on the
# central vertices. Counts of attached leaves appear in LEAVES below.
EXTRA = (
    (), ((0, 1),), ((0, 2),),
    ((0, 1), (0, 1)), ((0, 1), (0, 2)),
    ((0, 1), (0, 1), (0, 2)), ((0, 2), (1, 3)),
    ((2, 3), (2, 3)), ((2, 3), (2, 4), (3, 4)),
)


def labels(b):
    """Coordinate order of the divided values v_mu, including mu=(b,)."""
    def partitions(n, start=2):
        if not n:
            yield ()
        for k in range(start, n+1):
            for p in partitions(n-k, k):
                yield (k, *p)

    parts = sorted(partitions(b), key=lambda p: (len(p), p))
    assert parts[0] == (b,)
    return {p: i for i, p in enumerate(parts)}


def plus(x, y):
    return tuple(i+j for i, j in zip(x, y))


@cache
def central(edges, root, deleted):
    """Expand the planar polynomial after setting one column to zero.

    A term (u,v) is a monomial with first-coordinate exponents u and
    second-coordinate exponents v. Both tuples include the common root.
    """
    n = root+1
    unit = [tuple(int(i == j) for i in range(n)) for j in range(n)]
    poly = {((0,)*n, (0,)*n): 1}
    for i, j in edges:
        additions = []
        for a, b in ((i, j), (j, root), (root, i)):
            if deleted not in (a, b):
                additions.append((unit[a], unit[b], 1))
                additions.append((unit[b], unit[a], -1))
        result = Counter()
        for (u, v), c in poly.items():
            for p, q, sign in additions:
                result[plus(u, p), plus(v, q)] += c*sign
        poly = {term: c for term, c in result.items() if c}
    return poly


def pairing(exponents, index):
    """Convert the factorial pairing against f into a column and a scale."""
    if 1 in exponents:
        return None
    mu = tuple(sorted(i for i in exponents if i))
    return index[mu], prod(1-i for i in mu)


def graph_row(b, index, edges, counts, full=False):
    """Expand all surviving deletions of the indicated graph.

    Vertex s is the common root. Label i<s has counts[i] distinct leaves.
    A leaf cannot supply its first coordinate because f has no exponent
    one. Its Euler operator therefore leaves x_i - x_root. Group the
    choices of x_i by their number. The other choices supply -x_root.
    """
    s = len(counts)
    assert s+1+sum(counts) == b == len(edges)+sum(counts)
    assert all(0 <= i < s and 0 <= j < s and i != j for i, j in edges)
    if not full:
        # The four repeated brackets exclude every other deletion.
        assert edges[:4] == ((0, 1),)*4
        assert all(d >= 0 for d in counts)
    row = Counter()
    for r in range(s+1) if full else (0, 1, s):
        poly = central(edges, s, r)
        ranges = []
        for i, d in enumerate(counts):
            if r == s:
                ranges.append((d,))
            elif r == i:
                ranges.append((0,))
            else:
                ranges.append(range(d+1))
        for picked in product(*ranges):
            t = sum(counts)-sum(picked)
            leaf = picked+(t,)
            sign = (-1)**t * prod(comb(d, h) for d, h in zip(counts, picked))
            for (u, v), c in poly.items():
                x = plus(u, leaf)
                position = pairing(x, index)
                if position is None:
                    continue
                column, weight = position
                euler = prod(a+z for j, (a, z) in enumerate(zip(x, v)) if j != r)
                row[column] += c*weight*sign*euler
    return {i: c for i, c in row.items() if c}


def split_rows(index):
    """Build all pairwise split differences with >=3 untouched parts."""
    def pairs(parts):
        for x in sorted(set(parts)):
            rest = list(parts)
            rest.remove(x)
            for y in sorted(set(rest)):
                if y >= x:
                    others = rest.copy()
                    others.remove(y)
                    yield x, y, others

    def column(parts):
        return index[tuple(sorted(parts))]

    for mu, i in index.items():
        if len(mu) < 7:
            continue
        for x, y, others in pairs(mu):
            for z, t, rho in pairs(others):
                if (x, y) > (z, t):
                    continue
                row = Counter([i, column([x+y, z+t] + rho)])
                row.subtract([column([x, y, z+t] + rho), column([x+y, z, t] + rho)])
                yield row


def reduced(row, prime):
    return {i: c % prime for i, c in row.items() if c % prime}


def insert(pivots, row, prime):
    # Both known null vectors are checked over the integers.
    assert not row.get(0) and sum(row.values()) == 0
    vector = reduced(row, prime)
    while vector:
        j = max(vector)
        if j not in pivots:
            inv = pow(vector[j], -1, prime)
            pivots[j] = {i: x*inv % prime for i, x in vector.items()}
            return
        multiplier = vector[j]
        for i, x in pivots[j].items():
            value = (vector.get(i, 0)-multiplier*x) % prime
            if value:
                vector[i] = value
            else:
                vector.pop(i, None)


# Each (b, pattern) maps to lists of leaf counts at central vertices.
# The pattern is a zero-based index in EXTRA. The companion certificate
# selected these particular lists by pivoting. Any graphs of the required
# form give necessary equations, so rank verification needs no search.
LEAVES = {
    (10, 0): "0,4,2 1,2,3 0,2,4 0,0,6",
    (10, 2): "0,2,1,2 0,1,1,3 0,1,2,2",
    (10, 6): "0,0,1,1,2",
    (10, 7): "0,2,0,0,2 0,0,0,0,4",
    (12, 0): "0,6,2 2,4,2 1,4,3 0,4,4 1,2,5 0,2,6 0,0,8",
    (12, 1): "0,3,2,2",
    (12, 2): "0,4,1,2 0,3,1,3 0,3,2,2 0,2,1,4 0,2,2,3 0,2,3,2 0,1,1,5 0,1,2,4",
    (12, 3): "0,0,2,2,2",
    (12, 6): "0,2,1,1,2",
    (12, 8): "0,0,0,1,2,2",
    (14, 0): "0,8,2 2,6,2 1,6,3 0,6,4 2,4,4 1,4,5 0,4,6 1,2,7 0,2,8 0,0,10",
    (14, 1): "0,5,2,2 0,3,2,4 0,3,3,3",
    (14, 2): """
        0,6,1,2 0,5,1,3 1,4,1,3 0,5,2,2 1,4,2,2 0,4,1,4 0,4,2,3 0,4,3,2 0,3,1,5 0,3,2,4
        0,3,3,3
    """,
    (14, 3): "0,2,2,2,2 0,0,2,2,4 0,0,2,3,3",
    (14, 4): "0,2,1,2,3",
    (14, 6): "0,4,1,1,2",
    (14, 8): "0,2,0,1,2,2 1,1,0,1,2,2",
    (16, 0): """
        0,10,2 2,8,2 1,8,3 3,6,3 0,8,4 2,6,4 1,6,5 0,6,6 2,4,6 1,4,7 0,4,8 1,2,9 0,2,10
        0,0,12
    """,
    (16, 1): "0,7,2,2 1,5,2,3 0,5,2,4 0,5,3,3 0,3,2,6 0,3,3,5 0,3,4,4",
    (16, 2): """
        0,8,1,2 2,6,1,2 0,7,1,3 1,6,1,3 0,7,2,2 1,6,2,2 0,6,1,4 0,6,2,3 0,6,3,2 0,5,1,5
        1,4,1,5 0,5,2,4 1,4,2,4 0,5,3,3
    """,
    (16, 3): """
        0,4,2,2,2 1,2,2,2,3 0,2,2,2,4 0,2,2,3,3 0,0,2,2,6 0,0,2,3,5 0,0,2,4,4 0,0,3,3,4
    """,
    (16, 4): "0,5,1,2,2",
    (16, 5): "0,2,1,2,2,2",
    (16, 8): "0,2,0,1,3,3",
    (18, 0): """
        0,12,2 2,10,2 4,8,2 1,10,3 3,8,3 0,10,4 2,8,4 1,8,5 3,6,5 0,8,6 2,6,6 1,6,7 0,6,8
        2,4,8 1,4,9 0,4,10 1,2,11 0,2,12 0,0,14
    """,
    (18, 1): """
        0,9,2,2 2,7,2,2 1,7,2,3 0,7,2,4 0,7,3,3 1,5,2,5 1,5,3,4 0,5,2,6 0,5,3,5 0,5,4,4
        0,3,2,8 0,3,3,7 0,3,4,6 0,3,5,5
    """,
    (18, 2): """
        0,10,1,2 2,8,1,2 0,9,1,3 1,8,1,3 0,9,2,2 1,8,2,2 0,8,1,4 2,6,1,4 0,8,2,3 2,6,2,3
        0,8,3,2 2,6,3,2 0,7,1,5 1,6,1,5 0,7,2,4 1,6,2,4
    """,
    (18, 3): """
        0,6,2,2,2 2,4,2,2,2 1,4,2,2,3 0,4,2,2,4 0,4,2,3,3 1,2,2,2,5 1,2,2,3,4 1,2,3,3,3
        0,2,2,2,6 0,2,2,3,5 0,2,2,4,4
    """,
    (18, 5): "0,4,1,2,2,2",
    (18, 8): "0,2,1,2,3,3",
    (20, 0): """
        0,14,2 2,12,2 4,10,2 1,12,3 3,10,3 0,12,4 2,10,4 4,8,4 1,10,5 3,8,5 0,10,6 2,8,6
        1,8,7 3,6,7 0,8,8 2,6,8 1,6,9 0,6,10 2,4,10 1,4,11 0,4,12 1,2,13 0,2,14 0,0,16
    """,
    (20, 1): """
        0,11,2,2 2,9,2,2 1,9,2,3 0,9,2,4 2,7,2,4 0,9,3,3 2,7,3,3 1,7,2,5 1,7,3,4 0,7,2,6
        0,7,3,5 0,7,4,4 1,5,2,7 1,5,3,6 1,5,4,5 0,5,2,8 0,5,3,7 0,5,4,6 0,5,5,5 0,3,2,10
        0,3,3,9 0,3,4,8 0,3,5,7 0,3,6,6
    """,
    (20, 2): """
        0,12,1,2 2,10,1,2 0,11,1,3 1,10,1,3 3,8,1,3 0,11,2,2 1,10,2,2 3,8,2,2 0,10,1,4
        2,8,1,4 0,10,2,3 2,8,2,3 0,10,3,2 2,8,3,2 0,9,1,5 1,8,1,5 0,9,2,4 1,8,2,4
    """,
    (20, 3): """
        0,8,2,2,2 2,6,2,2,2 1,6,2,2,3 0,6,2,2,4 2,4,2,2,4 0,6,2,3,3 2,4,2,3,3 1,4,2,2,5
        1,4,2,3,4 1,4,3,3,3 0,4,2,2,6 0,4,2,3,5 0,4,2,4,4
    """,
    (20, 5): "0,6,1,2,2,2",
    (22, 0): """
        0,16,2 2,14,2 4,12,2 1,14,3 3,12,3 5,10,3 0,14,4 2,12,4 4,10,4 1,12,5 3,10,5
        0,12,6 2,10,6 4,8,6 1,10,7 3,8,7 0,10,8 2,8,8 1,8,9 3,6,9 0,8,10 2,6,10 1,6,11
        0,6,12 2,4,12 1,4,13 0,4,14 1,2,15 0,2,16 0,0,18
    """,
    (22, 1): """
        0,13,2,2 2,11,2,2 1,11,2,3 3,9,2,3 0,11,2,4 2,9,2,4 0,11,3,3 2,9,3,3 1,9,2,5
        1,9,3,4 0,9,2,6 2,7,2,6 0,9,3,5 2,7,3,5 0,9,4,4 2,7,4,4 1,7,2,7 1,7,3,6 1,7,4,5
        0,7,2,8 0,7,3,7 0,7,4,6 0,7,5,5 1,5,2,9 1,5,3,8 1,5,4,7 1,5,5,6 0,5,2,10 0,5,3,9
        0,5,4,8 0,5,5,7 0,5,6,6 0,3,2,12 0,3,3,11 0,3,4,10 0,3,5,9 0,3,6,8 0,3,7,7
    """,
    (22, 2): """
        0,14,1,2 2,12,1,2 4,10,1,2 0,13,1,3 1,12,1,3 3,10,1,3 0,13,2,2 1,12,2,2 3,10,2,2
        0,12,1,4 2,10,1,4 0,12,2,3 2,10,2,3 0,12,3,2 2,10,3,2 0,11,1,5 1,10,1,5 3,8,1,5
    """,
    (22, 3): """
        0,10,2,2,2 2,8,2,2,2 1,8,2,2,3 3,6,2,2,3 0,8,2,2,4 2,6,2,2,4 0,8,2,3,3 2,6,2,3,3
        1,6,2,2,5 1,6,2,3,4 1,6,3,3,3 0,6,2,2,6 2,4,2,2,6 0,6,2,3,5 2,4,2,3,5
    """,
    (22, 5): "0,8,1,2,2,2",
    (24, 0): """
        0,18,2 2,16,2 4,14,2 6,12,2 1,16,3 3,14,3 5,12,3 0,16,4 2,14,4 4,12,4 1,14,5
        3,12,5 5,10,5 0,14,6 2,12,6 4,10,6 1,12,7 3,10,7 0,12,8 2,10,8 4,8,8 1,10,9 3,8,9
        0,10,10 2,8,10 1,8,11 3,6,11 0,8,12 2,6,12 1,6,13 0,6,14 2,4,14 1,4,15 0,4,16
        1,2,17 0,2,18 0,0,20
    """,
    (24, 1): """
        0,15,2,2 2,13,2,2 4,11,2,2 1,13,2,3 3,11,2,3 0,13,2,4 2,11,2,4 0,13,3,3 2,11,3,3
        1,11,2,5 3,9,2,5 1,11,3,4 3,9,3,4 0,11,2,6 2,9,2,6 0,11,3,5 2,9,3,5 0,11,4,4
        2,9,4,4 1,9,2,7 1,9,3,6 1,9,4,5 0,9,2,8 2,7,2,8 0,9,3,7 2,7,3,7 0,9,4,6 2,7,4,6
        0,9,5,5 2,7,5,5 1,7,2,9 1,7,3,8 1,7,4,7 1,7,5,6 0,7,2,10 0,7,3,9 0,7,4,8 0,7,5,7
        0,7,6,6 1,5,2,11 1,5,3,10 1,5,4,9 1,5,5,8 1,5,6,7 0,5,2,12 0,5,3,11 0,5,4,10
        0,5,5,9 0,5,6,8 0,5,7,7 0,3,2,14 0,3,3,13 0,3,4,12 0,3,5,11 0,3,6,10 0,3,7,9
        0,3,8,8
    """,
    (24, 2): """
        0,16,1,2 2,14,1,2 4,12,1,2 0,15,1,3 1,14,1,3 3,12,1,3 0,15,2,2 1,14,2,2 3,12,2,2
        0,14,1,4 2,12,1,4 4,10,1,4 0,14,2,3 2,12,2,3 4,10,2,3 0,14,3,2 2,12,3,2
    """,
    (24, 3): """
        0,12,2,2,2 2,10,2,2,2 4,8,2,2,2 1,10,2,2,3 3,8,2,2,3 0,10,2,2,4 2,8,2,2,4
        0,10,2,3,3 2,8,2,3,3 1,8,2,2,5 3,6,2,2,5 1,8,2,3,4 3,6,2,3,4 1,8,3,3,3 0,8,2,2,6
        2,6,2,2,6 0,8,2,3,5
    """,
    (24, 5): "0,10,1,2,2,2",
    (26, 0): """
        0,20,2 2,18,2 4,16,2 6,14,2 1,18,3 3,16,3 5,14,3 0,18,4 2,16,4 4,14,4 6,12,4
        1,16,5 3,14,5 5,12,5 0,16,6 2,14,6 4,12,6 1,14,7 3,12,7 5,10,7 0,14,8 2,12,8
        4,10,8 1,12,9 3,10,9 0,12,10 2,10,10 4,8,10 1,10,11 3,8,11 0,10,12 2,8,12 1,8,13
        3,6,13 0,8,14 2,6,14 1,6,15 0,6,16 2,4,16 1,4,17 0,4,18 1,2,19 0,2,20 0,0,22
    """,
    (26, 1): """
        0,17,2,2 2,15,2,2 4,13,2,2 1,15,2,3 3,13,2,3 0,15,2,4 2,13,2,4 4,11,2,4 0,15,3,3
        2,13,3,3 4,11,3,3 1,13,2,5 3,11,2,5 1,13,3,4 3,11,3,4 0,13,2,6 2,11,2,6 0,13,3,5
        2,11,3,5 0,13,4,4 2,11,4,4 1,11,2,7 3,9,2,7 1,11,3,6 3,9,3,6 1,11,4,5 3,9,4,5
        0,11,2,8 2,9,2,8 0,11,3,7 2,9,3,7 0,11,4,6 2,9,4,6 0,11,5,5 2,9,5,5 1,9,2,9
        1,9,3,8 1,9,4,7 1,9,5,6 0,9,2,10 2,7,2,10 0,9,3,9 2,7,3,9 0,9,4,8 2,7,4,8 0,9,5,7
        2,7,5,7 0,9,6,6 2,7,6,6 1,7,2,11 1,7,3,10 1,7,4,9 1,7,5,8 1,7,6,7 0,7,2,12
        0,7,3,11 0,7,4,10 0,7,5,9 0,7,6,8 0,7,7,7 1,5,2,13 1,5,3,12 1,5,4,11 1,5,5,10
        1,5,6,9 1,5,7,8 0,5,2,14 0,5,3,13 0,5,4,12 0,5,5,11 0,5,6,10 0,5,7,9 0,5,8,8
        0,3,2,16 0,3,3,15 0,3,4,14 0,3,5,13 0,3,6,12 0,3,7,11 0,3,8,10
    """,
    (26, 2): """
        0,18,1,2 2,16,1,2 4,14,1,2 0,17,1,3 1,16,1,3 3,14,1,3 5,12,1,3 0,17,2,2 1,16,2,2
        3,14,2,2 5,12,2,2 0,16,1,4 2,14,1,4 4,12,1,4 0,16,2,3
    """,
    (26, 3): """
        0,14,2,2,2 2,12,2,2,2 4,10,2,2,2 1,12,2,2,3 3,10,2,2,3 0,12,2,2,4 2,10,2,2,4
        4,8,2,2,4 0,12,2,3,3 2,10,2,3,3 1,10,2,2,5 3,8,2,2,5 1,10,2,3,4 3,8,2,3,4
        1,10,3,3,3 0,10,2,2,6 2,8,2,2,6 0,10,2,3,5 1,8,2,2,7
    """,
    (26, 5): "0,12,1,2,2,2",
    (28, 0): """
        0,22,2 2,20,2 4,18,2 6,16,2 1,20,3 3,18,3 5,16,3 7,14,3 0,20,4 2,18,4 4,16,4
        6,14,4 1,18,5 3,16,5 5,14,5 0,18,6 2,16,6 4,14,6 6,12,6 1,16,7 3,14,7 5,12,7
        0,16,8 2,14,8 4,12,8 1,14,9 3,12,9 5,10,9 0,14,10 2,12,10 4,10,10 1,12,11 3,10,11
        0,12,12 2,10,12 4,8,12 1,10,13 3,8,13 0,10,14 2,8,14 1,8,15 3,6,15 0,8,16 2,6,16
        1,6,17 0,6,18 2,4,18 1,4,19 0,4,20 1,2,21 0,2,22 0,0,24
    """,
    (28, 1): """
        0,19,2,2 2,17,2,2 4,15,2,2 1,17,2,3 3,15,2,3 5,13,2,3 0,17,2,4 2,15,2,4 4,13,2,4
        0,17,3,3 2,15,3,3 4,13,3,3 1,15,2,5 3,13,2,5 1,15,3,4 3,13,3,4 0,15,2,6 2,13,2,6
        4,11,2,6 0,15,3,5 2,13,3,5 4,11,3,5 0,15,4,4 2,13,4,4 4,11,4,4 1,13,2,7 3,11,2,7
        1,13,3,6 3,11,3,6 1,13,4,5 3,11,4,5 0,13,2,8 2,11,2,8 0,13,3,7 2,11,3,7 0,13,4,6
        2,11,4,6 0,13,5,5 2,11,5,5 1,11,2,9 3,9,2,9 1,11,3,8 3,9,3,8 1,11,4,7 3,9,4,7
        1,11,5,6 3,9,5,6 0,11,2,10 2,9,2,10 0,11,3,9 2,9,3,9 0,11,4,8 2,9,4,8 0,11,5,7
        2,9,5,7 0,11,6,6 2,9,6,6 1,9,2,11 1,9,3,10 1,9,4,9 1,9,5,8 1,9,6,7 0,9,2,12
        2,7,2,12 0,9,3,11 2,7,3,11 0,9,4,10 2,7,4,10 0,9,5,9 2,7,5,9 0,9,6,8 2,7,6,8
        0,9,7,7 2,7,7,7 1,7,2,13 1,7,3,12 1,7,4,11 1,7,5,10 1,7,6,9 1,7,7,8 0,7,2,14
        0,7,3,13 0,7,4,12 0,7,5,11 0,7,6,10 0,7,7,9 0,7,8,8 1,5,2,15 1,5,3,14 1,5,4,13
        1,5,5,12 1,5,6,11 1,5,7,10 1,5,8,9 0,5,2,16 0,5,3,15 0,5,4,14 0,5,5,13 0,5,6,12
        0,5,7,11 0,5,8,10 0,5,9,9 0,3,2,18 0,3,3,17
    """,
    (28, 2): """
        0,20,1,2 2,18,1,2 4,16,1,2 6,14,1,2 0,19,1,3 1,18,1,3 3,16,1,3 5,14,1,3 0,19,2,2
        1,18,2,2 3,16,2,2 5,14,2,2 0,18,1,4 2,16,1,4 4,14,1,4 0,18,2,3
    """,
    (28, 3): """
        0,16,2,2,2 2,14,2,2,2 4,12,2,2,2 1,14,2,2,3 3,12,2,2,3 5,10,2,2,3 0,14,2,2,4
        2,12,2,2,4 4,10,2,2,4 0,14,2,3,3 2,12,2,3,3 1,12,2,2,5 3,10,2,2,5 1,12,2,3,4
        3,10,2,3,4 1,12,3,3,3 0,12,2,2,6 2,10,2,2,6 4,8,2,2,6 0,12,2,3,5 1,10,2,2,7
    """,
    (28, 5): "0,14,1,2,2,2",
}


def main(compare):
    if compare:
        import certificate as other

    for prime in PRIMES:
        assert all(prime % n for n in range(2, isqrt(prime)+1))
    print("moduli", *PRIMES)
    print("b  variables  split-rank  added-graphs  total-rank  nullity")
    triangles = 0
    for b in range(4, 30, 2):
        index = labels(b)
        pivots = {p: {} for p in PRIMES}
        if compare:
            companion = other.System(b)
            assert companion.ind == index

        def record(row):
            for p in PRIMES:
                insert(pivots[p], row, p)

        def rank():
            first = len(pivots[PRIMES[0]])
            assert all(len(group) == first for group in pivots.values())
            return first

        for row in split_rows(index):
            record(row)
        partial = rank()
        graphs = 0

        for data in SMALL.get(b, ()):
            edges = tuple((int(s), int(t)) for s, t in data.split())
            row = graph_row(b, index, edges, (0,)*(b-1), full=True)
            record(row)
            if compare:
                shifted = [(i+1, j+1) for i, j in edges]
                assert reduced(row, other.P) == other.graph(companion, shifted)
            graphs += 1
        central.cache_clear()

        for (n, pattern), values in LEAVES.items():
            if n != b:
                continue
            extra = EXTRA[pattern]
            edges = ((0, 1),)*4+extra
            selected = {}
            for text in values.split():
                counts = tuple(map(int, text.split(",")))
                row = graph_row(b, index, edges, counts)
                record(row)
                selected[counts] = row
                triangles += 1
                graphs += 1
            if compare:
                for q, old in other.triangle_rows(companion, 3+len(extra), extra):
                    if q in selected:
                        assert reduced(selected.pop(q), other.P) == old
                    if not selected:
                        break
                assert not selected

        total = rank()
        nullity = len(index)-total
        print(f"{b:2d}{len(index):11d}{partial:12d}{graphs:14d}{total:12d}{nullity:9d}",
              flush=True)
        assert total == partial+graphs and nullity == 2
    assert triangles == 832
    print(triangles, "selected triangle equations and 7 small graph equations checked")
    print("Two null directions before imposing the centered relation.")
    print("After removing that relation the kernel multiplicity is one.")
    if compare:
        print("All selected graph rows agree with the companion modulo", other.P)


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--standalone"]):
        raise SystemExit("Use python3 -B verify.py [--standalone] with assertions enabled")
    main(not sys.argv[1:])
