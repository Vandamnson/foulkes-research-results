"""Newton recurrence in five transposed row letters and one or two core letters."""
from itertools import combinations,product
from functools import lru_cache
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys


@lru_cache(None)
def shifts(gamma,j,i):
    if i>sum(x>=j for x in gamma):  # may still straighten after staircase subtraction
        if i>sum(x+4-h>=j for h,x in enumerate(gamma)): return ()
    dot=[x+4-h for h,x in enumerate(gamma)]
    out=Counter()
    for I in combinations([h for h,x in enumerate(dot) if x>=j],i):
        line=tuple(x-j*(h in I) for h,x in enumerate(dot))
        if len(set(line))<5: continue
        sign=(-1)**sum(a<b for a,b in combinations(line,2))
        nu=tuple(x-4+h for h,x in enumerate(sorted(line,reverse=True)))
        if all(x<=y for x,y in zip(nu,gamma)):
            out[nu]+=sign
    return tuple((k,c) for k,c in out.items() if c)


@lru_cache(None)
def ordinary_site(n,gamma,u,s):
    # The remaining core degree is determined by row degree and count.
    tot=sum(gamma)-s*n
    if u<0 or u>tot or gamma[0]>n or (s==2 and u!=tot): return 0
    if n==0: return int(not sum(gamma))
    if s==1 and 2*u>tot: return ordinary_site(n,gamma,tot-u,s)
    ans=0
    for j in range(1,n+1):
        for i in range(s,6):
            q=i-s
            if q*j>tot: continue
            powers=(q,) if s==2 else range(max(0,q-(tot-u)//j),min(q,u//j)+1)
            for nu,c in shifts(gamma,j,i):
                if nu[0]>n-j: continue
                t=sum(ordinary_site(n-j,nu,u-z*j,s) for z in powers)
                ans+=(-1)**(i*(j-1))*c*t
    assert ans>=0 and ans%n==0,(n,gamma,u,s,ans)
    return ans//n


@lru_cache(None)
def strips(gamma):
    return tuple((nu,sum(gamma)-sum(nu)) for nu in product(*(
        range(y,x+1) for x,y in zip(gamma,gamma[1:]+(0,)))))


def value(a,d,gamma):
    p=a-1
    assert a%2 and len(gamma)==5 and sum(gamma)==3*a-1-d and gamma[0]<a and d<p
    S=T=0
    for nu,r in strips(gamma):
        if r>p: continue
        S+=(-1)**r*ordinary_site(a,nu,p-d-r,2)
        for xi,t in strips(nu):
            if r+t>2*p-d: continue
            # Core Weyl numerator in the two-letter case.
            T+=(-1)**(r+t)*(ordinary_site(a+1,xi,p-r,1)-ordinary_site(a+1,xi,p+1-r,1))
    assert 0<=S<=T
    print(a,d,gamma,S,T,flush=True)
    return S,T


if __name__=="__main__":
    ordinary=run_path(str(Path(__file__).resolve().parents[1]/"consecutive-window"/"ordinary.py"))["ordinary"]
    print("a delta gamma S T")
    for lam in [(9,9,8,4),(9,9,7,5),(9,8,8,5),(9,8,7,5,1),(9,7,6,6,2)]:
        g=tuple(sum(x>=j for x in lam) for j in range(5,10))
        assert value(5,(lam+(0,))[4],g)==(ordinary(5,6,lam),ordinary(6,5,lam))
    value(15,2,(9,9,8,8,8))
    for v in ((1,2) if '--full' in sys.argv else (1,)):
        a=8*v+9
        g=(6*v+5,)*3+(5*v+5,v+6)
        assert value(a,0,g)[0]>0
