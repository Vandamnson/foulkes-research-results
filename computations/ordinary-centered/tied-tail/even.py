"""Finite rank checks for Even.md, §1. No imports except stdlib."""
from itertools import combinations, combinations_with_replacement
from collections import defaultdict
from math import comb, factorial
MOD = 1009
assert all(MOD % i for i in range(2, 32))

def image(n, edge_id, marker, old_edges):
    vector = {(sum(1 << e for e in old_edges), 0): 1}
    for i in reversed(marker):
        new = defaultdict(int)
        for (x, y), value in vector.items():
            for l in range(n):
                if i == l or y & (1 << l):
                    continue
                e = edge_id[(min(i,l), max(i,l))]
                if x & (1 << e):
                    continue
                sign = ((i > l) + (x & ((1 << e)-1)).bit_count()
                        + (y & ((1 << l)-1)).bit_count()) % 2
                new[(x | (1 << e), y | (1 << l))] += -value if sign else value
        vector = {key: value % MOD for key, value in new.items() if value % MOD}
    return vector

def include(vector, basis):
    while vector:
        pivot = min(vector)
        value = vector[pivot]
        if pivot not in basis:
            s = pow(value,-1,MOD)
            basis[pivot] = {k: (s*v) % MOD for k,v in vector.items()}
            return True
        for k,u in basis[pivot].items():
            v = (vector.get(k,0)-value*u) % MOD
            if v:
                vector[k] = v
            elif k in vector:
                del vector[k]
    return False

def check(n,j,p):
    edges = list(combinations(range(n), 2))
    edge_id = {e:i for i,e in enumerate(edges)}
    tested, full, bases = 0, 0, defaultdict(dict)
    for edge_tuple in combinations(range(len(edges)),p):
        deg = [0]*n
        for e in edge_tuple:
            i,l = edges[e]
            deg[i] += 1
            deg[l] += 1
        for marker in combinations_with_replacement(range(n),j):
            wt = deg.copy()
            for i in marker:
                wt[i] += 1
            if any(a<b for a,b in zip(wt,wt[1:])):
                continue
            tested += 1
            ways = factorial(n)
            for v in set(wt):
                ways //= factorial(wt.count(v))
            full += ways
            vector = image(n,edge_id,marker,edge_tuple)
            assert include(vector, bases[tuple(wt)]), (n,j,p,marker,edge_tuple)
    assert full == comb(n+j-1,j) * comb(len(edges),p)
    return tested,full

print('n  tested-columns  rank-by-weight-symmetry')
for n in range(2,8):
    vals = [check(n,j,p) for j in range(1,n) for p in range(n-j)]
    print(n, sum(a for a,b in vals), sum(b for a,b in vals), flush=True)


checks = 0
for b in range(4, 102, 2):
    for j in range(1, b-2):
        # Evaluate the normalized multinomial coefficient from the b-th powers in G.
        exponents = (b-j,)+(1,)*j
        c = 0
        for v in range(j+1):
            term = 1
            for i, d in enumerate(exponents):
                term *= (j if i == v else -1)**d
            c += term
        assert c == (-j)**(b-j)-j*j != 0
        checks += 1
print("even-width leading coefficients", checks)
