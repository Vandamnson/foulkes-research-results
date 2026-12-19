"""Small outer degrees at L=3a-1. Check exact ordinary multiplicities."""
from pathlib import Path
from functools import cache
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'cap-separation'))
from steps import ordinary,partitions,weight
from direct import shifts,atoms

@cache
def differences(v,t):
    # Count cycle assignments with the same size and remaining weight.
    rows=Counter()
    for m in atoms(tuple(x//t for x in v),sum(v)//t):
        w=tuple(sorted((x-t*y for x,y in zip(v,m) if x!=t*y),reverse=True))
        rows[sum(m),w]+=1
    return tuple((d,w,k) for (d,w),k in rows.items())

@cache
def W(n,c,v):
    if sum(v)>n*c:return 0
    if not v:return 1
    a=0
    for t in range(1,n+1):
        if t>v[0]:a+=W(n-t,c,v)
        else:a+=sum(k*W(n-t,c,w) for d,w,k in differences(v,t) if d<=c)
    assert a%n==0
    return a//n

@cache
def alternating(mu):
    wt=Counter()
    for shift,sign in shifts(len(mu)+1):
        v=tuple(x+y for x,y in zip(mu,shift[1:]))
        if min(v)>=0:wt[tuple(sorted(filter(None,v),reverse=True))]+=sign
    return tuple((w,k) for w,k in wt.items() if k)

def M(n,c,mu):
    return sum(k*W(n,c,v) for v,k in alternating(mu))

def run(a):
    L=3*a-1
    seen=legal=equal=skip=0
    total=[0,0]
    for m in range(a+1,L+1):
        for tail in partitions(L-m,m,a-2):
            mu=(m,)+tail
            seen+=1
            assert a*m-L>=m
            for b in range(a+1,m+1):
                if a*b-L<m:
                    skip+=1
                    continue
                left=M(a,b,mu)
                right=M(b,a,mu)
                if a<=5:
                    assert left==ordinary(a,b,(a*b-L,)+mu)
                    assert right==ordinary(b,a,(a*b-L,)+mu)
                assert 0<=left<=right,(a,b,mu,left,right)
                legal+=1
                equal+=left==right
                total[0]+=left
                total[1]+=right
    print(a,seen,legal,equal,legal-equal,skip,*total,flush=True)
    weight.cache_clear()
    W.cache_clear()
    alternating.cache_clear()
    differences.cache_clear()

if __name__=='__main__':
    print('a tails comparisons equal strict illegal sum-source sum-target')
    for a in range(2,9):run(a)
