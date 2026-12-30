"""Test both branches of tree surgery and the binary determinant identity."""
from collections import Counter
from itertools import product
from math import prod
from random import Random

rand = Random(90504)


def tree(vs):
    # Random recursive tree with vertex order shuffled.
    seq = list(vs)
    rand.shuffle(seq)
    return [(seq[j], rand.choice(seq[:j])) for j in range(1, len(seq))]


def component(start, edges):
    found = {start}
    change = True
    while change:
        change = False
        for i, j in edges:
            if (i in found) != (j in found):
                change = True
                found.update((i, j))
    return found


def check(n, m):
    S = set(range(n))
    T = set(range(n, n+m))
    first = tree(S)
    second = tree(T)
    edges = first+second
    deg = Counter(x for e in edges for x in e)
    leaves = Counter({x: max(0, 2-deg[x])+rand.randrange(3) for x in S | T})
    orig = deg+leaves
    vectors = [(1, j+1) for j in range(n+m+1)]

    def bracket(i, j):
        (a, b), (c, d) = vectors[i], vectors[j]
        return a*d-b*c

    def evaluate(E, L):
        return prod(bracket(i, j) for i, j in E)*prod(
            bracket(i, -1)**t for i, t in L.items())

    count = 0
    for i, j in first:
        for w in T:
            if deg[w] != 1:
                continue
            vals = []
            for attach, free in [(i, j), (j, i)]:
                E, L = edges.copy(), leaves.copy()
                E.remove((i, j))
                E.append((attach, w))
                L[w] -= 1
                L[free] += 1
                assert L[w] >= 0
                assert Counter(x for e in E for x in e)+L == orig
                small = component(free, E)
                big = component(w, E)
                assert small < S and T < big
                assert not (small & big) and small | big == S | T
                vals.append(evaluate(E, L))
            assert evaluate(edges, leaves) == vals[0]-vals[1]
            count += 1
    return count


print("two-branch determinant comparisons", sum(
    check(n, m) for n, m in product(range(2, 12), repeat=2) for _ in range(5)))
