"""Integer expansion checks for the small centred polynomials and the two-slot step."""
from itertools import combinations, permutations
from math import comb

def check(caps, edges, expected):
    p = {(): 1}
    for i, j in edges:
        q = {}
        for key, c in p.items():
            for t, sgn in ((i, 1), (j, -1)):
                a = tuple(sorted(key + (t,)))
                q[a] = q.get(a, 0) + sgn*c
        p = {k: v for k, v in q.items() if v}
    assert all(all(k.count(i) <= a for i, a in enumerate(caps)) for k in p)
    m = len(caps)
    if len(edges) == m:
        coeff = [p.get(tuple(range(m)), 0)]
    else:
        assert len(edges) == m-1
        coeff = [p.get(tuple(j for j in range(m) if j != i), 0) for i in range(m)]
    assert coeff == expected, (edges,coeff)
    return tuple(coeff)

def trees():
    for caps, edges in [
        ([4,2,1,1],[(0,1),(0,1),(0,2),(0,3)]),
        ([3,3,1,1],[(0,1),(0,1),(0,2),(1,3)]),
        ([3,2,2,1],[(0,1),(0,1),(0,2),(2,3)]),
        ([2,2,2,2],[(0,1),(0,1),(2,3),(2,3)])]:
        print('four vertices',caps,check(caps,edges,[4 if min(caps)==2 else -2]))
    rows=set()
    for p in permutations([1,2,3]):
        path = (0,) + p + (4,)
        rows.add(check([1,2,2,2,1],list(zip(path,path[1:])),
                       [1 if i in (0,p[1],4) else -1 for i in range(5)]))
    print('path coefficients',sorted(rows))
    print('isolating pair',check([1,2,2,2],[(0,1),(2,3),(2,3)],[2,-2,0,0]))
    for i in (2,3,4):
        edges = [(0,1),(1,i)]+[(0,j) for j in (2,3,4) if i!=j]
        print('two highs',check([3,2,1,1,1],edges,[1 if j in (0,i) else -1 for j in range(5)]))

def two_slots(b):
    # Coefficients are indexed by the size-(b-2) subset A of 2b-2 labels.
    # The equation changes sign across every disjoint pair of vertices.
    universe = frozenset(range(2*b-2))
    start = frozenset(range(b-2))
    signs, ahead = {start:1}, [start]
    odd_cycle = False
    for a in ahead:
        for t in combinations(universe-a,b-2):
            c=frozenset(t)
            if c not in signs:
                signs[c]=-signs[a]
                ahead.append(c)
            elif signs[c]==signs[a]:
                odd_cycle = True
    assert len(signs)==comb(2*b-2,b-2) and odd_cycle
    print('b',b,'polarized coefficients',len(signs),'connected, sign contradiction')

if __name__ == '__main__':
    trees()
    for b in range(3,11):
        two_slots(b)
