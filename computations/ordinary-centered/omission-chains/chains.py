"""Construct ordered markers after determinant exchanges in arbitrary rank."""
from random import Random
from collections import Counter
from itertools import permutations
from math import prod

rand = Random(135751)


def det(cols):
    n = len(cols)
    return sum((-1)**sum(i > j for t, i in enumerate(p) for j in p[t+1:]) *
               prod(col[row] for col, row in zip(cols, p))
               for p in permutations(range(n)))


def swap(A, i, B, j):
    C, D = A.copy(), B.copy()
    C[i], D[j] = D[j], C[i]
    return C, D


for r in range(2, 6):
    for _ in range(20):
        A, B = [[tuple(rand.randrange(-5, 6) for _ in range(r))
                 for _ in range(r)] for k in range(2)]
        i = rand.randrange(r)
        assert det(A)*det(B) == sum(det(C)*det(D)
                                    for j in range(r) for C, D in [swap(A, i, B, j)])
print("80 oriented determinant exchanges, ranks 2 to 5")


def check(r, m, w):
    # Omit the separate main and terminal factors. w blocks plus one seed.
    edges = [list(range(i*r, i*r+r)) for i in range((w+1)*m)]
    # Make repeats on at most w*m incidences by identifying disjoint pairs.
    total = w*m//2
    for z in range(rand.randrange(total+1)):
        i, j = rand.sample(range(len(edges)), 2)
        a, b = rand.randrange(r), rand.randrange(r)
        if edges[i][a] not in edges[j]:
            edges[j][b] = edges[i][a]
    d = Counter(x for e in edges for x in e)
    assert sum(n for n in d.values() if n > 1) <= w*m
    def count(e):
        return sum(d[x] > 1 for x in e)
    moves = 0
    for j in range(len(edges)):
        while count(edges[j]) > 1:
            k = next(i for i, e in enumerate(edges) if count(e) == 0)
            u = next(i for i, x in enumerate(edges[j]) if d[x] > 1)
            edges[j], edges[k] = swap(edges[j], u, edges[k], rand.randrange(r))
            moves += 1
    assert Counter(x for e in edges for x in e) == d
    assert all(len(set(e)) == r and count(e) <= 1 for e in edges)
    edges.sort(key=count)
    assert all(count(e) == 0 for e in edges[:m])
    marked = set()
    seen = set()
    for j in range(w+1):
        chunk = [x for e in edges[j*m:(j+1)*m] for x in e]
        if j:
            new = {x for x in chunk if d[x] > 1 and x not in seen}
            alone = [x for x in chunk if d[x] == 1]
            assert len(new) <= m and len(alone) >= m
            group = new.union(alone[:m-len(new)])
            assert len(group) == m and group.isdisjoint(seen)
            marked.update(group)
        seen.update(chunk)
    assert len(marked) == w*m
    assert all(n == 1 or x in marked for x, n in d.items())
    return moves


cases = moves = 0
for r in range(2, 11):
    for M in (4, 6, 10, 16):
        for w in (0, 1, 2, 4, 7):
            for _ in range(5):
                moves += check(r, M, w)
                cases += 1
assert moves > 0
print("marker tests", cases, "exchange steps", moves, "ranks 2 to 10")
