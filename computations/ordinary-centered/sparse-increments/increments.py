"""Check the sparse bounds on ordinary plethysm coefficients and count their surplus."""
from functools import cache
from itertools import product
from math import comb
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'scalar-channel'))
from direct import ordinary,weight,atoms,shifts

def strips(mu,k):
    for v in product(*(range(x-y+1) for x,y in zip(mu,mu[1:]+(0,)))):
        if sum(v)==k:yield tuple(t-u for t,u in zip(mu,v) if t>u)

@cache
def sites(v,l,lo,hi):
    """Weight via the multiset recurrence with simultaneous minimum and maximum."""
    if not l:return int(not v)
    if not lo*l<=sum(v)<=hi*l:return 0
    a=0
    for j in range(1,l+1):
        for u in atoms(tuple(x//j for x in v),hi):
            if sum(u)<lo:continue
            t=tuple(sorted((x-j*y for x,y in zip(v,u) if x>j*y),reverse=True))
            a+=sites(t,l-j,lo,hi)
    assert a%l==0
    return a//l

@cache
def schur(mu,l,lo,hi):
    if not mu:return int(l==0)
    if not (lo*l<=sum(mu)<=hi*l and len(mu)<=l):return 0
    s=0
    for shift,sign in shifts(len(mu)):
        v=tuple(x+y for x,y in zip(mu,shift))
        if min(v)>=0:s+=sign*sites(tuple(sorted(filter(None,v),reverse=True)),l,lo,hi)
    assert s>=0
    return s

def bound(mu,l,lo,hi,p,t=0):
    return sum(schur(beta,l,lo,hi) for eta in strips(mu,p) for beta in strips(eta,t))

def cutoff(N,R):
    if N<R:return -1
    # Test (1) at 1/2 by clearing denominators.
    prefix=0
    for j in range(N-R+1):
        if j and not (comb(N,j)>R*comb(N,j-1) or 3**N>prefix*2**R):
            return j-1
        prefix+=comb(N,j)*2**(N-j)
    return N-R

def check(a,n,mu):
    m=mu[0]
    assert a<n and m+sum(mu)<=a*a
    R=len(mu)
    N=n-((m+a-2)//(a-1))*R
    L=cutoff(N,R)
    J=min(n-3,cutoff(N-R-1,R))
    raw=gain=shifted=cost=0
    for l in range(min(n,sum(mu)//2+1)):
        if l<=L:
            h=bound(mu,l,2,min(a-1,n-l),n)
            w=bound(mu,l,3,a,n-l)
            assert h<=w
            raw+=h;shifted+=w
        if l<=J:
            p=n-l-1
            s=bound(mu,l,3,a,p,2)-bound(mu,l,3,a,p+1,1)
            assert s>=0
            gain+=s
        if l<a:cost+=bound(mu,l,2,m,n)
    def M(j,c):return ordinary(j,c,(j*c-sum(mu),)+mu)
    K=M(n,a)-M(n-1,a)
    C=M(a,n)-M(a,n-1)
    assert K>=shifted+gain>=raw and cost>=C>=0
    return (L,J,raw,shifted,gain,K,C,cost)

if __name__=='__main__':
    print('a n mu support double-support transferred full extra K C cost-upper')
    count=extra=surplus=total=hit=0
    for a,r,ss in [(6,2,10),(7,2,10),(9,2,12),(11,2,14),(12,2,15),
                   (14,2,16),(15,2,18),(10,3,8),(13,3,9),(15,3,10)]:
        for n in (a+1,a+2):
            for d in range(0,4):
                best=None
                for j in range(1,min(n+d,ss)+1):
                    for k in (range(1,min(j,3)+1) if r==3 else [0]):
                        mu=(n+d,j)+((k,) if k else ())
                        if sum(mu)+mu[0]>a*a:continue
                        out=check(a,n,mu)
                        L,J,raw,shift,g,K,C,upper=out
                        count+=1
                        extra+=g>0
                        surplus+=shift>raw
                        total+=C>0
                        hit+=C>0 and shift+g>=upper
                        score=(shift<upper<=shift+g,g>0 and C>0,shift>raw,upper if shift+g>=upper else -upper)
                        if best is None or score>best[0]:best=(score,mu,out)
                if best is not None:print(a,n,best[1],*best[2],flush=True)
        weight.cache_clear();sites.cache_clear()
    print('cases extra-positive transfer-surplus positive-cost positive-cost-covered')
    print(count,extra,surplus,total,hit)
