"""Unmarked perfect matchings and the distinguished three-label test."""
from collections import Counter
from itertools import combinations
from marked import expand, partitions


def matching(p, perm):
    b, s = sum(p), len(p)
    d = p + (0,)*(b-s)
    leaves = iter(range(s, b))
    L = [tuple(next(leaves) for _ in range(x-1)) for x in p]
    assert next(leaves, None) is None
    edges = [(i, l) for i in range(s) for l in L[i]]
    expected = Counter({(i, ()): 2 for i in range(s, b)})
    for i, j in zip(perm[::2], perm[1::2]):
        edges.extend([(i, j)]*2)
        for u, v in ((i, j), (j, i)):
            expected[u, (v,)+L[u]] += 1
            for l in L[v]:
                expected[u, tuple(sorted((l,)+L[u]))] -= 1
    assert expand(d, edges, -1) == expected
    # Terms potentially surviving when s exceeds the old maximum by one.
    top = Counter({(u, B): a for (u, B), a in expected.items()
                   if u < s and all(j < s for j in B)})
    assert all(d[u] == 1 and len(B) == 1 and a == 1
               for (u, B), a in top.items())


def triple(b, d):
    s = b-d+1
    h, i, j = 0, 1, 2
    profile = (d-1,)+(1,)*s+(0,)*(d-2)
    edges = [(h, j)]*2+[(h, i), (i, s+1)]
    edges += [(h, l) for l in range(s+2, b)]
    expected = Counter({(j, (h,)): 1, (j, (i,)): -1})
    if d == 3:
        expected[h, (i, j)] = 1
    for k in range(3, s, 2):
        edges.extend([(k, k+1)]*2)
        expected[k, (k+1,)] = expected[k+1, (k,)] = 1
    top = Counter({(u, B): a for (u, B), a in expand(profile, edges, -1).items()
                   if u <= s and all(k <= s for k in B)})
    assert top == expected, (b, d, top, expected)


if __name__ == "__main__":
    for b in range(4, 18, 2):
        cases = 0
        possible = []
        for p in partitions(b):
            s = len(p)
            if s % 2:
                continue
            if s < b and (sum(x >= 2 for x in p)-1)*(b-s) == p.count(2):
                possible.append(tuple(x for x in p if x > 1))
            for i, j in combinations(range(s), 2):
                perm = (i, j)+tuple(k for k in range(s) if k not in (i, j))
                matching(p, perm)
                cases += 1
        assert sorted(possible) == [(2, 2)]+[(d,) for d in range(3, b, 2)]
        for d in range(3, b, 2):
            triple(b, d)
        print(b, "matchings", cases, "triples", b//2-1)
