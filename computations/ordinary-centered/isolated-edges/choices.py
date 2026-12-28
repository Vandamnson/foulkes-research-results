"""Rational bracket identities for the six-triple test.

Each old coefficient is an integer sum of bracket graphs. In one fixed
multidegree we dehomogenize (p_i,q_i) to (t_i,1). Row reduction uses only
multiples of T, W, a doubled pair with an attachment, or a tripled edge.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations

SEEDS = [
    (-2, "012 014 034 035 236 247"),
    (-1, "012 012 034 035 246 347"),
    ( 2, "012 013 034 035 246 247"),
    ( 1, "012 013 024 025 346 347"),
]
TARGET = ((0,2), (0,5), (0,6), (2,7), (3,4), (3,4))


def tests():
    for scale, word in SEEDS:
        for p in permutations([5,6,7]):
            perm = list(range(5))+list(p)
            tri = tuple(tuple(perm[int(i)] for i in t) for t in word.split())
            assert len(tri) == 6
            assert [sum(i in t for t in tri) for i in range(8)] == [4,2,3,3,3,1,1,1]
            yield scale, tri


def coefficients(r):
    out = defaultdict(Counter)

    def walk(tri, used, graph, scale):
        if not tri:
            out[tuple(sorted(used))][tuple(sorted(graph))] += scale
            return
        a = tri[0]
        # Cycling through a triple leaves its sign unchanged.
        for j in range(3):
            x,y,z = a[j:]+a[:j]
            if (r in a and x != r) or x in used:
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


def relations(d, attachments):
    heavy = [i for i,x in enumerate(d) if x>=2]
    for a,b,c in combinations(heavy,3):
        yield ((a,b),(b,c),(a,c)), None
    for a,b,c,e in combinations(heavy,4):
        first = ((a,b),(c,e))*2
        for other in [((a,c),(b,e)), ((a,e),(b,c))]:
            yield first, other*2
    if not attachments:
        return
    for a in heavy:
        if d[a] < 3:
            continue
        for b in heavy:
            if b != a:
                for c,x in enumerate(d):
                    if x and c != a:
                        yield ((a,b),(a,b),(a,c)), None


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
def space(d, attachments):
    pivots = {}
    for f,g in relations(d, attachments):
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


def verify(graphs, attachments=True):
    weights = Counter(i for e in next(iter(graphs)) for i in e)
    labels = sorted(weights, key=lambda i:(-weights[i],i))
    d = tuple(weights[i] for i in labels)
    total = {}
    for graph,scale in graphs.items():
        if scale:
            assert weights == Counter(i for e in graph for i in e)
            translated = tuple((labels.index(a),labels.index(b)) for a,b in graph)
            subtract(total, polynomial(translated), -scale)
    assert not remainder(total, space(d, attachments)), d
    return d


if __name__ == "__main__":
    hits = 0
    for r in range(-1,8):
        cases = Counter()
        for marks,graphs in sorted(coefficients(r).items()):
            if not any(graphs.values()):
                continue
            if r == 1 and marks == (0,2,3,4):
                graphs[TARGET] += 48
                hits += 1
                print("receiver", r, "marks", marks, "factor -48")
            cases[verify(graphs)] += 1
        print("receiver", r, "nonempty lists", sum(cases.values()),
              "degree patterns", len(cases), "all remainders zero")
    assert hits == 1

    # Swap the middle of a path with an endpoint of an unused pair.
    # Only triangles and pairing differences are allowed here.
    a = ((0,1),(0,1),(0,2),(2,3),(4,5),(4,5))
    b = ((0,1),(0,1),(0,4),(4,3),(2,5),(2,5))
    print("middle swap", verify({a:1, b:-1}, attachments=False), "zero remainder")
