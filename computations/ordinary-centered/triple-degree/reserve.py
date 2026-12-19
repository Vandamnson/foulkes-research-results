"""Pieri count for all low profiles with two equal largest positions."""
from pathlib import Path
import sys
from functools import cache
from demand import targets
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sparse-increments'))
from increments import schur,sites
from itertools import product

@cache
def predecessors(mu,d):
    if d>mu[0]:return ()
    return tuple(tuple(t-z for t,z in zip(mu,sub) if t>z)
            for sub in product(*(range(min(d,i-j)+1) for i,j in zip(mu,mu[1:]+(0,))))
            if sum(sub)==d)

@cache
def component(mu,count,lo,hi):
    if len(mu)>count or not lo*count<=sum(mu)<=hi*count:return 0
    return schur(mu,count,lo,hi)

@cache
def low(r,d,nu):
    k=sum(nu)-r
    assert 0<=k<r
    A=B=0
    for l in range(k+1):
        if k>l*(d-2):continue
        for v in predecessors(nu,r-l):
            A+=component(v,l,2,d-1)
        for v in predecessors(nu,r):
            B+=component(v,l,1,d-2)
    assert A>=B
    return A-B

def supply(p,later,mu,limit=10**10):
    r=p-2
    total=0
    # Smallest excess first, since the count grows very quickly.
    for d in reversed(range(3,(sum(mu)-r)//2+1)):
        for nu in predecessors(mu,2*d):
            total+=low(r,d,nu)
            if total>=limit:return total
    return total


def check(p,later):
    need=targets(p,later)
    for mu,n in sorted(need.items()):
        actual=supply(p,later,mu,n)
        assert actual>=n,(p,later,mu,actual,n)
    print(p,int(later),len(need),sum(need.values()),max(need.values()),flush=True)

def shift(p,later):
    prior=targets(p,later)
    higher=targets(p+2,later)
    for mu,n in higher.items():
        A,B,*tail=mu
        short=((A-2,B-2) if B>=12 else (A-4,B))+tuple(tail)
        assert prior[short]==n,(p,mu,short,prior.get(short),n)
    return len(higher)

if __name__=='__main__':
    print('p first-later shapes charges largest')
    for p in range(13,26):
        check(p,False)
        if p>=24:check(p,True)
        low.cache_clear()
        predecessors.cache_clear()
        sites.cache_clear()
    print('shift tests through p=100',
          sum(shift(p,later) for p in range(24,99) for later in (False,True)))
