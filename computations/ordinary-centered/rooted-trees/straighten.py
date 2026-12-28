"""Recover the two local identities by exact polynomial row reduction."""
from collections import Counter
from fractions import Fraction
from itertools import combinations


def all_graphs(d):
    if not any(d):
        yield ()
        return
    i = next(i for i, a in enumerate(d) if a)
    for j in range(i+1, len(d)):
        if d[j]:
            r = tuple(a-(k in (i,j)) for k, a in enumerate(d))
            for rest in all_graphs(r):
                yield ((i,j),)+rest


def polynomial(n, edges):
    # Evaluate binary columns as (y_i,1). The degree at each label is fixed.
    out = Counter({(0,)*n: 1})
    for i,j in edges:
        temp = Counter()
        for v,a in out.items():
            for x,s in ((i,1), (j,-1)):
                w = list(v)
                w[x] += 1
                temp[tuple(w)] += a*s
        out = temp
    return out


def local(d, old, new, scale):
    n = len(d)
    pivots = {}

    def reduce(row):
        v = {m: Fraction(c) for m,c in row.items() if c}
        while v:
            m = min(v)
            if m not in pivots:
                return {k: x/v[m] for k,x in v.items()}
            a = v[m]
            for k,x in pivots[m].items():
                v[k] = v.get(k,0)-a*x
                if not v[k]:
                    del v[k]
        return {}

    for t in (3,4):
        for s in combinations(range(n),t):
            r = tuple(x-2*(i in s) for i,x in enumerate(d))
            if min(r)<0:
                continue
            if t == 3:
                a,b,c = s
                moves = [(((a,b),(b,c),(c,a)), None)]
            else:
                a,b,c,e = s
                moves = [(((a,b),(c,e))*2, g*2)
                         for g in (((a,c),(b,e)), ((a,e),(b,c)))]
            for extra in set(tuple(sorted(g)) for g in all_graphs(r)):
                for left,right in moves:
                    v = polynomial(n, extra+left)
                    if right:
                        v.subtract(polynomial(n, extra+right))
                    w = reduce(v)
                    if w:
                        pivots[min(w)] = w

    for g in [old,new]:
        assert tuple(sum(i in edge for edge in g) for i in range(n)) == d
    val = polynomial(n, old)
    rhs = polynomial(n, new)
    assert val[(1,)*n] == scale*rhs[(1,)*n] != 0
    assert reduce(rhs)
    for key,c in rhs.items():
        val[key] -= scale*c
    assert not reduce(val)
    print("degrees", d, "rank", len(pivots), "factor", scale, "remainder zero")


def rooted(children, edges=()):
    """Enumerate recursive trees by all increasing labelings."""
    if not children:
        yield edges
        return
    # This helper uses parent indices in order of creation.
    for i in range(children[0]):
        yield from rooted(children[1:], edges+((i,children[0]),))


def normalize(edges):
    # A root here represents a label already covered by the doubled pairs.
    roots = {0}
    forest = set(edges)
    fresh = len(forest)+1
    leaves = {v for i,v in forest if not any(j==v for j,_ in forest)}
    steps = 0
    while True:
        children = {v: [] for v in range(fresh)}
        for v,w in sorted(forest):
            children[v].append(w)
        done = True
        for c,x in sorted(forest):
            if c not in roots:
                continue
            mid = next((w for w in children[x] if children[w]), None)
            if mid is not None:
                y = children[mid][0]
                forest -= {(c,x),(x,mid),(mid,y)}
                forest.add((c,y))
                roots.update([x,mid])
            elif len(children[x]) >= 2:
                y,z = children[x][:2]
                forest -= {(c,x),(x,y),(x,z)}
                forest.update([(c,y),(x,fresh),(fresh,z)])
                roots.update([x,fresh+1])
                fresh += 2
            else:
                continue
            done = False
            steps += 1
            assert steps <= len(edges)
            break
        if done:
            break
    assert {v for i,v in forest if not children[v]} == leaves
    assert sum(len(children[v]) for v in roots) == len(leaves)
    assert all((len(ch) <= 1 and all(not children[w] for w in ch))
               for v,ch in children.items() if v not in roots)
    assert len(forest) <= 2*len(leaves)
    return steps


if __name__ == "__main__":
    c,d,x,w,y = range(5)
    pair = ((c,d),)*2
    local((3,2,2,2,1), pair+((c,x),(x,w),(w,y)),
          pair+((x,w),(x,w),(c,y)), Fraction(-1,2))
    c,d,x,y,z,a,b = range(7)
    local((3,2,3,1,1,2,2), pair+((c,x),(x,y),(x,z),(a,b),(a,b)),
          pair+((x,b),(x,b),(c,y),(x,a),(a,z)), Fraction(1))
    for size in range(1,9):
        steps = [normalize(e) for e in rooted(list(range(1,size+1)))]
        print("edges", size,"trees", len(steps), "max steps", max(steps))
