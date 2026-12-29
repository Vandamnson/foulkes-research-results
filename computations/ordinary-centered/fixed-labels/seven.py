"""Exact membership checks for the seven-triple identity.

Keep label 0 fixed. Put its binary column at (1,0) and the others at
(t_i,1). This determines each relative invariant at fixed multidegree.
Every membership uses only actual products of the specified relations.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product

DEG = (3,3,3,3,3,3,1,1,1)
SEEDS = [
    (-4, "013 014 025 135 246 247 358"),
    ( 2, "012 024 034 135 136 257 458"),
    (-1, "012 023 024 135 136 457 458"),
    ( 3, "014 014 025 135 236 237 458"),
]
TARGET = ((0,6),(0,7),(0,8),(2,3),(2,3),(4,5),(4,5))


def tests():
    for c, word in SEEDS:
        for p,q in product(permutations(range(2,6)), permutations(range(6,9))):
            perm = (0,1)+p+q
            tri = tuple(tuple(perm[int(i)] for i in t) for t in word.split())
            assert len(tri) == 7 and all(len(set(t)) == 3 for t in tri)
            assert tuple(sum(i in t for t in tri) for i in range(9)) == DEG
            yield c, tri


def coefficients(r):
    out = defaultdict(Counter)

    def walk(tri, used, graph, scale):
        if not tri:
            out[tuple(sorted(used))][tuple(sorted(graph))] += scale
            return
        a = tri[0]
        # Cyclically move the selected entry to the front.
        for j in range(3):
            x,y,z = a[j:]+a[:j]
            if r in a and x != r:
                continue
            if x in used or (x == 0 and r > 0):
                continue
            new = graph+(tuple(sorted((y,z))),)
            walk(tri[1:], used if x == r else used|{x}, new, scale*(1 if y<z else -1))

    for scale, tri in tests():
        walk(tri, set(), (), scale)
    return out


@lru_cache(None)
def polynomial(graph):
    if not graph:
        return {(): 1}
    i,j = graph[0]
    assert i != j
    if i == 0:
        return polynomial(graph[1:])
    if j == 0:
        return {m:-x for m,x in polynomial(graph[1:]).items()}
    out = Counter()
    for m,x in polynomial(graph[1:]).items():
        out[tuple(sorted((i,)+m))] += x
        out[tuple(sorted((j,)+m))] -= x
    return {i:x for i,x in out.items() if x}


def subtract(v, w, c):
    for m,x in w.items():
        v[m] = v.get(m,0)-c*x
        if not v[m]:
            del v[m]


@lru_cache(None)
def tails(d):
    # A collection of multipliers of prescribed multidegree. Its
    # completeness is unnecessary. We only claim span memberships.
    n = len(d)
    k = sum(d)//2

    def rec(i, a, b):
        if i == n:
            if len(a) == len(b) == k:
                yield tuple(zip(a,b))
            return
        for x in range(d[i]+1):
            if len(a)+x > k or len(b)+d[i]-x > len(a):
                continue
            yield from rec(i+1, a+(i,)*x, b+(i,)*(d[i]-x))
    return list(rec(0,(),()))


def relations(d, allow):
    heavy = [i for i,x in enumerate(d) if i and x>=2]
    for a,b,c in combinations(heavy,3):
        yield ((a,b),(b,c),(a,c)), None
    for a,b,c,e in combinations(heavy,4):
        first = ((a,b),(c,e))*2
        for other in [((a,c),(b,e)), ((a,e),(b,c))]:
            yield first, other*2
    if allow:
        for a in heavy:
            yield ((0,a),(0,a)), None


def remainder(v, pivots):
    # Only zero remainder is being tested, so a missing leading pivot
    # with a nonzero term suffices to reject a candidate.
    while v:
        m = min(v)
        if m not in pivots:
            return v
        subtract(v, pivots[m], v[m])
    return v


@lru_cache(None)
def space(d, allow):
    pivots = {}
    for f,g in relations(d, allow):
        left = tuple(t-sum(i in edge for edge in f) for i,t in enumerate(d))
        if min(left) < 0:
            continue
        for tail in tails(left):
            v = polynomial(f+tail).copy()
            if g:
                subtract(v, polynomial(g+tail), 1)
            v = remainder(v, pivots)
            if v:
                p = min(v)
                pivots[p] = {i:Fraction(x,v[p]) for i,x in v.items()}
    return pivots


def verify(graphs, allow, weights):
    pad = ((0,9),) if allow else ()
    if allow:
        weights[0] += 1
        weights[9] = 1
    labels = [0]+sorted((i for i in weights if i), key=lambda i:(-weights[i],i))
    d = tuple(weights[i] for i in labels)
    total = {}
    for graph,scale in graphs.items():
        if scale:
            assert weights == Counter(i for e in graph+pad for i in e)
            translated = tuple((labels.index(a),labels.index(b)) for a,b in graph+pad)
            subtract(total, polynomial(translated), -scale)
    assert not remainder(total, space(d, allow)), (d, allow)
    return d


if __name__ == "__main__":
    hits = 0
    kinds = Counter()
    print("products including repetitions", len(list(tests())))
    for r in range(-1,9):
        counts = Counter()
        for marks,graphs in sorted(coefficients(r).items()):
            assert r not in marks and len(marks) == 7-(DEG[r] if r>=0 else 0)
            assert r <= 0 or 0 not in marks
            weights = Counter({i:x-(i in marks) for i,x in enumerate(DEG)
                               if i != r and x > (i in marks)})
            if any(i and v >= 3 for i,v in weights.items()):
                counts["cap"] += 1
                continue
            assert r != 0
            allow = r > 0 or 0 in marks
            if r == 1 and marks == (2,3,4,5):
                graphs[TARGET] -= 288
                hits += 1
                print("receiver", r, "marks", marks, "factor 288")
            d = verify(graphs, allow, weights)
            counts["padded" if allow else "plain"] += 1
            kinds[d,allow] += 1
        print("receiver",r,"cap",counts["cap"],"plain",counts["plain"],
              "padded",counts["padded"],"all remainders zero")
    assert hits == 1
    for (d,allow),count in sorted(kinds.items()):
        print("degrees",d,"allow squares at 0",allow,"cases",count)
