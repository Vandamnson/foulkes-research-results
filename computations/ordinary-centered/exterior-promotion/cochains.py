"""Test cohomology of the linear complex with coefficients in commuting y."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from insertion import act, basis, rank


def blocks(q,s,j,p,t,odd):
    terms = defaultdict(list)
    if p < 0:
        return terms
    for u, a in basis(q,s-1,j,odd):
        for x, b in basis(q,s,p,not odd):
            for y in combinations_with_replacement(range(q),t):
                w = tuple(i+k-y.count(l) for l,(i,k) in enumerate(zip(a,b)))
                if all(i>=k for i,k in zip(w,w[1:])):
                    terms[w].append((y,(u,x)))
    return terms


def differential(q,odd,col):
    d = Counter()
    for (y, f), c in col.items():
        for z in range(q):
            for img, k in act(f,odd,z):
                d[tuple(sorted((*y,z))),img] += c*k
    return {row:b for row,b in d.items() if b}


def main():
    stats = Counter()
    for q in range(2,6):
        for s in range(1,q):
            for t in range(1,q-s+1):
                for j in range(s+t,q+1):
                    for p in range(q-j+1):
                        for odd in (False,True):
                            mid = blocks(q,s,j,p,t,odd)
                            left = blocks(q,s,j+1,p-1,t-1,odd)
                            for w, rows in mid.items():
                                first = [differential(q,odd,{f:1}) for f in left[w]]
                                assert all(not differential(q,odd,c) for c in first)
                                assert all(set(c).issubset(rows) for c in first)
                                second = [differential(q,odd,{f:1}) for f in rows]
                                r1, r2 = rank(first), rank(second)
                                assert r1+r2==len(rows), (q,s,j,p,t,odd,w,r1,r2)
                                stats['blocks'] += 1
                                stats['middle dimension'] += len(rows)
                                stats['incoming rank'] += r1
                                stats['outgoing rank'] += r2
    print('Higher cohomology checks',dict(sorted(stats.items())))


if __name__=='__main__':
    main()
