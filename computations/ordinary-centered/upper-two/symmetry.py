"""Finite eigenspace losses and symplectic root counts."""
from collections import Counter
from itertools import combinations, combinations_with_replacement as words
from math import comb


def finite(k,m):
    total = tight = 0
    for rows in words(range(m),k):
        dist = Counter(rows)
        if len(dist)==1:
            continue
        R = (k*k-sum(a*a for a in dist.values()))//2
        losses = Counter((x+y)%m for x,y in combinations(rows,2))
        left = comb(k,2)-max(losses.values())
        assert 2*left>=2*R-k
        for f in (3,4):
            assert f*left>=2*R
            if f*left==2*R:
                assert k==6 and f==3 and sorted(dist.values())==[3,3]
                a,b = dist
                assert losses.most_common(1)==[((a+b)%m,9)]
                tight += 1
        total += 1
    return total,tight


def check_core():
    for f in (3,4):
        for m in range(2,10):
            for x in words(range(m),f):
                D = f*f-sum(a*a for a in Counter(x).values())
                cubic = Counter(sum(w)%m for w in words(x,3))
                assert comb(f+2,3)-max(cubic.values())>=D


def symplectic(f,n):
    cases = equal = 0
    for x in words(range(5),n):
        p = sum(v>0 for v in x)
        if not p:
            continue
        v = x+tuple(-i for i in x)
        J = sum(i+j>0 for i,j in combinations(v,2))
        roots = sum(i+j<0 for i,j in words(v,2))
        assert roots==J+p and J>=comb(p,2)+2*p*(n-p)
        assert (f-1)*J>=roots
        if (f-1)*J==roots:
            assert f==n==3 and min(x)==max(x)>0
            for parts in ((2,1),(1,1,1)):
                assert sum(comb(j+1,2) for j in parts)<roots
            equal += 1
        cases += 1
    return cases,equal


if __name__ == "__main__":
    check_core()
    for k in (6,8,10,12):
        vals = [finite(k,m) for m in range(2,8)]
        print("k",k,"finite tests",sum(a for a,b in vals),"exceptional",sum(b for a,b in vals))
    for f in (3,4):
        results = [symplectic(f,n) for n in range(3,13)]
        print("f",f,"root tests",sum(a for a,b in results),"equalities",sum(b for a,b in results))
