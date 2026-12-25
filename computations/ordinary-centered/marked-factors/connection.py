"""Test the rational change of variables on pairs of quaternary quartics."""
from collections import Counter
from itertools import combinations_with_replacement as multisets, permutations, product
from math import prod
from random import Random

D = range(4)
R = Random(83144)


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


# Two copies of each symmetric 4-tensor. Each column is contracted
# against the volume element. Entries are symmetric tensor coordinates.
terms = Counter()
signs = {p: sign(p) for p in permutations(D)}
for cols in product(signs, repeat=4):
    rows = tuple(tuple(sorted(w)) for w in zip(*cols))
    terms[rows] += prod(signs[p] for p in cols)
terms = [(c, w) for w, c in terms.items() if c]
print("nonzero contraction terms after grouping", len(terms))


def data(P):
    total = 0
    grad = Counter()
    for c, w in terms:
        y = [P[i//2][v] for i, v in enumerate(w)]
        total += c*prod(y)
        for i, v in enumerate(w):
            grad[i//2, v] += c*prod(y[:i]+y[i+1:])
    return total, grad


def numerator(G, Q):
    # Four times the differential, by symmetrizing v times a cubic.
    return tuple(sum(a*U.count(t)*Q[i][U[:U.index(t)]+U[U.index(t)+1:]]
                     for (i, U), a in G.items() if t in U) for t in D)


def rand(order, restrict):
    return [{w: R.randrange(-6, 7) if not restrict or w.count(3) == 1 else 0
             for w in multisets(D, order)} for _ in range(2)]


def check(restrict):
    P, Q = rand(4, restrict), rand(3, restrict)
    A, G = data(P)
    assert A
    val = numerator(G, Q)
    if restrict:
        assert val[3] == 0
    for v in [(1, 0, 0, 0), (1, -3, 5, 7), (0, 0, 0, 1),
              (0, -1, 0, 0), (0, 0, 1, 0)]:
        translated = [{U: x+4*sum(v[t]*P[i][tuple(sorted(U+(t,)))] for t in D)
                       for U, x in W.items()} for i, W in enumerate(Q)]
        assert numerator(G, translated) == tuple(x+16*A*y for x, y in zip(val, v))
    return A


for restricted in (False, True):
    values = [check(restricted) for _ in range(12)]
    print("restricted", restricted, "translation tests", 5*len(values),
          "first invariant", values[0])
print("new component zero on all 12 restricted lists")
