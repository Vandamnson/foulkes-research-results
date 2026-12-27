"""Extract lengths of simultaneous highest weights by Weyl differences."""
from itertools import combinations, permutations
from collections import Counter
assert __debug__


def shifts(d):
    for p in permutations(range(d)):
        s=sum(a>b for i,a in enumerate(p) for b in p[i+1:])
        yield tuple(j-i for i,j in enumerate(p)),(-1)**s


def lengths(d,h):
    weights=Counter()
    for labels in combinations(range(d*d),h):
        p=[0]*(2*d)
        for x in labels:
            i,j=divmod(x,d)
            p[i]+=1
            p[d+j]+=1
        weights[tuple(p)]+=1
    # Only dominant weights which occur can be highest weights.
    highest=0
    for t in weights:
        A,B=t[:d],t[d:]
        if tuple(sorted(A,reverse=True))!=A or tuple(sorted(B,reverse=True))!=B: continue
        m=sum(s*z*weights[tuple(x+y for x,y in zip(t,u+v))]
              for u,s in shifts(d) for v,z in shifts(d))
        assert m in (0,1)
        if m:
            assert B==tuple(sum(a>j for a in A) for j in range(d))
            assert sum(x>0 for x in t)<=h+1
            highest+=1
    return highest


if __name__=='__main__':
    for d in (2,3,4):
        pairs=[lengths(d,h) for h in range(d*d+1)]
        from math import comb
        assert all(pairs) and sum(pairs)==comb(2*d,d)
        print("dimension",d,"highest pairs per exterior degree",pairs)
