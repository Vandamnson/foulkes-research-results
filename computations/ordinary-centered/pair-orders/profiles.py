"""Order-five canonical kernel, its orders at a pair, from direct split evaluations and pair polarization.
"""
from collections import Counter
from pathlib import Path
from math import gcd,comb,prod,factorial
from itertools import product
from functools import cache
from random import Random
import sys
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here.parent/x) for x in ('square-flags','cartan-relations')]
from jets import tails,columns,F,det,expand,unpack
from weights import K
assert __debug__

def kernel(C):
    n=len(C)
    assert not det(C)
    for i in range(n):
        v=[(-1)**j * det([r[:j]+r[j+1:] for k,r in enumerate(C) if k!=i]) for j in range(n)]
        if any(v):
            w=v
            w=[x//gcd(*w) for x in w]
            if next(x for x in w if x)<0:w=[-x for x in w]
            assert all(sum(x*y for x,y in zip(r,w))==0 for r in C)
            return w
    raise ValueError('nullity too large')

@cache
def split_values(seed):
    rng=Random(seed+649)
    u=[[rng.randrange(-7,8) for _ in range(5)] for _ in range(5)]
    table=Counter()
    for choice in product(range(5),repeat=5):
        z=tuple(choice.count(i) for i in range(5))
        table[z]+=prod(row[j] for row,j in zip(u,choice))*prod(map(factorial,z))
    return table

def orbit(P):
    r=F(5,5,P)
    L=list(columns(P,r))
    polys=[{tuple((5-sum(unpack(t)),*unpack(t)) for t in m):z
            for m,z in expand(col).items()} for col in L]
    # The published nullity is one. Rank r-1 of any sample suffices.
    C=[]
    for i in range(r):
        values=split_values(i)
        C.append([sum(z*prod(values[x] for x in m) for m,z in poly.items())
                  for poly in polys])
    v=kernel(C)
    out=Counter()
    for a,poly in zip(v,polys):
        for slots,z in poly.items():
            out[slots]+=a*z
    return {m:z for m,z in out.items() if z},v

def order(S):
    # Ordered distinguished pair, the rest still in the symmetric quotient.
    # Each averaged monomial -> 20 choices, with duplicates counted.
    # Compute constant term through the first nonzero term with v2=v1+tw.
    for q in range(6):
        c=Counter()
        for m,x in S.items():
            for i,b in enumerate(m):
                for j,a in enumerate(m):
                    if i==j:continue
                    rest=m[:min(i,j)]+m[min(i,j)+1:max(i,j)]+m[max(i,j)+1:]
                    for w,y in pieces(a,q):
                        v=tuple(a1+a2-z for a1,a2,z in zip(a,b,w))
                        c[v,w,rest]+=x*y
        if any(c.values()):
            return q,sum(x!=0 for x in c.values())
    raise ValueError('zero form')

@cache
def pieces(a,q):
    if not a:
        return [((),1)] if q==0 else []
    return [((i,)+v,comb(a[0],i)*w) for i in range(min(a[0],q)+1)
            for v,w in pieces(a[1:],q-i)]

if __name__=='__main__':
    for P,k in zip(tails,K,strict=True):
        assert P==tuple(x for x in k[1:] if x)
        S,v=orbit(P)
        q,N=order(S)
        print(k,'coordinates',v,'terms',len(S),'pair order',q,'leading terms',N,flush=True)
        assert q==(0 if k==K[0] else 2)
