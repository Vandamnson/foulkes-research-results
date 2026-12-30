"""Enumerate all simple uniform hypergraphs in several small ranks.
For each core compute the largest disjoint extension and the greatest
spectator weight, and test both bounds of Sections 10 and 11.
"""
from math import factorial, prod, comb


def run(n, r):
    edges = [i for i in range(1 << n) if i.bit_count() == r]
    size = 1 << len(edges)
    M = [[0]*size for _ in range(r)]
    W = [[0]*size for _ in range(r+1)]
    for core in range(1 << n):
        c = core.bit_count()
        if c > r:
            continue
        masks = []
        for e in edges:
            neighbors = sum(1 << i for i,f in enumerate(edges) if (e & f & ~core) == 0)
            masks.append((neighbors, c-(core & e).bit_count()))
        matching = [0]*size
        spectator = [0]*size
        for H in range(1,size):
            i = (H & -H).bit_length()-1
            h = H & (H-1)
            mask, weight = masks[i]
            rest = h & mask
            matching[H] = matching[h]
            spectator[H] = spectator[h]
            if weight:
                spectator[H] = max(spectator[H], weight+spectator[rest])
            elif c < r:
                matching[H] = max(matching[H], 1+matching[rest])
            if c < r:
                M[c][H] = max(M[c][H], matching[H])
            W[c][H] = max(W[c][H], spectator[H])
    for H in range(size):
        assert H.bit_count() <= factorial(r)*prod(max(1,M[j][H]) for j in range(r))
        for c in range(1,r+1):
            assert W[c][H] <= sum(comb(c,j)*(c-j)*M[j][H] for j in range(c))
    return size


total = 0
for n,r in [(6,1),(6,2),(5,3),(6,4),(7,6)]:
    count = run(n,r)
    total += count
    print('vertices', n, 'rank', r, 'families', count)
print('all families', total)
