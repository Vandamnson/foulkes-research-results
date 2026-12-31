"""Exact one-letter checks for the finite-cap statement."""
from branch import partitions, Counter, cache
from itertools import combinations_with_replacement
from math import gcd


def rank(columns):
    pivots = {}
    for col in columns:
        u = dict(col)
        while u:
            key = min(u)
            if key not in pivots:
                pivots[key] = u
                break
            v = pivots[key]
            x,y = u[key],v[key]
            w = {a:q for a in u.keys()|v.keys() if (q:=y*u.get(a,0)-x*v.get(a,0))}
            g = gcd(*w.values())
            u = {a:b//g for a,b in w.items()}
    return len(pivots)


@cache
def projected(p,c,k,d):
    # Use the symmetrized monomial basis normalized as averages.
    if d<p*k or 2*d>p*c:
        return 0
    cols = []
    keep = []
    for a in partitions(d,p,c):
        col = Counter()
        for i,x in enumerate(a):
            if x:
                b = a[:i]+(x-1,)+a[i+1:]
                col[tuple(sorted(b,reverse=True))]+=x
        cols.append(col)
        if min(a)<k:
            keep.append(col)
    return len(cols)-rank(cols)-len(keep)+rank(keep)


@cache
def positive(r,c,d,k=1):
    if d<r*k:
        return 0
    return sum(1 for a in partitions(d,r,c) if min(a)>=k)


def test():
    counts=Counter()
    for r in range(4,8):
        for c in range(4,11):
            for t in range(1,min(c,5)):
                for d in range(r,min(((r-1)*c+1)//2,24)+1):
                    G = positive(r,c,d)-positive(r,c,d-1)
                    bound = amended = 0
                    for p in range(2,r+1):
                        for L in combinations_with_replacement(range(1,t+1),r-p):
                            high = d-sum(L)
                            if high+d-L.count(1)>p*c:
                                continue
                            term = projected(p,c,t+1,high)
                            amended+=term
                            if high+d<=p*c:
                                bound+=term
                    assert 0<=bound<=amended<=G
                    counts["low-site bounds"]+=1
                    counts["singleton improvement"]+=amended>bound
    for p in range(2,7):
        for k in range(2,5):
            for c in range(k,14):
                for delta in range(c-k+1):
                    d = p*k+delta
                    if delta+d>(p-1)*(c-k):
                        continue
                    stable=positive(p,d,d,k)-positive(p,d,d-1,k)
                    assert stable==projected(p,c,k,d)
                    counts["intact images"]+=1
                    counts["positive above cap"]+=stable>0 and d>c
    assert projected(3,8,3,11)==0 and projected(3,11,3,11)>0
    print("counterexample",projected(3,8,3,11),projected(3,11,3,11))
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    test()
