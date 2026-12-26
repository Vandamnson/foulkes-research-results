"""Newton recurrence in five transposed row letters and one or two core letters."""
from itertools import combinations,product
from functools import lru_cache
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys
from math import comb


@lru_cache(None)
def shifts(gamma,j,i):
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


# Evaluate the first core variable at BASE for the target only.
# There are at most 80 site generators. At most 26 sites are used in the checks.
# Every free Schur multiplicity at a given core weight fits into a single digit.
WIDTH=comb(80+26-1,26).bit_length()
BASE=1<<WIDTH


@lru_cache(None)
def complete(q,j):
    return sum(1<<(z*j*WIDTH) for z in range(q+1))


@lru_cache(None)
def series(n,gamma,s):
    tot=sum(gamma)-s*n
    if tot<0 or gamma[0]>n: return 0
    if n==0: return int(not sum(gamma))
    ans=0
    for j in range(1,min(n,gamma[0]+4)+1):
        for i in range(s,min(5,s+tot//j)+1):
            coeff=0
            for nu,c in shifts(gamma,j,i):
                if nu[0]<=n-j:
                    coeff+=c*series(n-j,nu,s)
            if coeff:
                t=1 if s==2 else complete(i-s,j)
                ans+=(-1)**(i*(j-1))*coeff*t
    assert ans>=0 and ans%n==0
    return ans//n


def ordinary_site(n,gamma,u,s):
    assert 0<=n<=26
    tot=sum(gamma)-s*n
    if u<0 or u>tot or gamma[0]>n: return 0
    if s==2: return series(n,gamma,s) if u==tot else 0
    return (series(n,gamma,s)>>(u*WIDTH))&(BASE-1)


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
