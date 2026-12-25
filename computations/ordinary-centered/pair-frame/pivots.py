"""Exact translation ranks for the pair frame and the equations on generators."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import comb
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"uniform-pairs"))
import operators as op


def setup(d):
    op.d = d-1  # constructor uses empty degree op.d-1
    op.w = d
    op.hit.cache_clear()


def rank(rows):
    v = {}
    for row in rows:
        w = list(map(Q, row))
        for j, x in enumerate(w):
            if not x:
                continue
            if j not in v:
                v[j] = [z/x for z in w]
                break
            w = [z-x*y for z, y in zip(w, v[j])]
    return len(v)


def eval_q(p):
    out = 0
    pairs = [(0, 1), (0, 2), (1, 2)]
    for (g,), c in p.items():
        _, word, rows = g
        if rows in pairs and len(set(word)) == 1 and word[0] != op.w:
            out += c*(pairs.index(rows) == word[0] % 3)
    return out


def matrix(d, i, v, j, ops):
    rows = []
    for a in combinations(range(3), i):
        for pos in combinations_with_replacement(range(d), d-2+i+v-j):
            z = op.site(pos+(d,)*j, a+(3,)*v)
            vals = [eval_q(op.der(z, *o)) for o in ops]
            if any(vals):
                rows.append(vals)
    return rows


def dims(t, i, v, j):
    return comb(3, i)*comb(2*t-3+i+v-j, t-1)


def check(d):
    setup(d)
    U = [("K", x, y) for y in range(3) for x in range(d)]
    V = [("K", x, 3) for x in range(d)]
    A = [("A", x) for x in range(d)]
    D = [("D", y, 3) for y in range(3)]
    C = [("K", d, y) for y in range(3)]
    W = [("K", d, 3)]
    tests = [(1, 1, 0, D), (2, 1, 0, V), (2, 0, 1, A),
             (3, 0, 1, C), (2, 1, 1, W), (3, 0, 0, U)]
    for i, v, j, ops in tests:
        mat = matrix(d, i, v, j, ops)
        assert rank(mat) == len(ops)
        assert dims(d, i, v, j)-len(ops) >= dims(d-1, i, v, j)
    print("d", d, "pivot ranks", *(len(ops) for i, v, j, ops in tests))
    return U+V+A+D+C+W


def bracket(z, u, v):
    sign = 1 if u[0] == v[0] == 'K' else -1
    return op.combine([(op.der(op.der(z, *v), *u), 1),
                       (op.der(op.der(z, *u), *v), sign)])


def relations():
    d = 3
    ops = check(d)
    nonzero = 0
    cases = []
    for i, v, j in product(range(4), range(2), range(2)):
        for a in combinations(range(3), i):
            rows = a+(3,)*v
            for pos in combinations_with_replacement(range(d), d-2+i+v-j):
                cases.append(op.site(pos+(d,)*j, rows))
    # K operators precede A and D up to the last deficit contractions.
    for a, b in combinations_with_replacement(ops, 2):
        u, v = (b, a) if a[0] != 'K' else (a, b)
        for z in cases:
            x = bracket(z, u, v)
            goal = {}
            if u[0] == 'K' and v[0] == 'A' and u[1] == v[1]:
                goal = op.der(z, 'K', d, u[2])
            if u[0] == 'K' and v[0] == 'D' and u[2] == v[1]:
                goal = op.der(z, 'K', u[1], 3)
            assert x == goal, (z, u, v, goal, x)
            nonzero += int(bool(x))
    print("generators", len(cases), "operator pairs", comb(len(ops)+1, 2),
          "nonzero commutators", nonzero)


if __name__ == "__main__":
    relations()
    for dim in (4, 5, 6):
        check(dim)
