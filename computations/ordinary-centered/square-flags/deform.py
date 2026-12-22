"""Compressed positive-kernel and canonical comparisons on highest vectors.
All matrix entries and ranks are computed over Q. No third-party modules.
"""
from pathlib import Path
import sys
from collections import Counter
from math import prod, factorial
from fractions import Fraction as Q
from functools import cache
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tangent-transfer'))
from square import highest, split
assert __debug__

def multisets(w,cap,lo=()):
    if not any(w):
        yield ()
        return
    for v in product(*(range(x+1) for x in w)):
        if 0<sum(v)<=cap and v>=lo:
            for tail in multisets(tuple(x-y for x,y in zip(w,v)),cap,v):
                yield (v,)+tail

@cache
def fact(m):
    return prod(factorial(v) for v in m)

@cache
def expand(n,f,ms):
    """In normalized orbit averages, discard all powers over the cap."""
    if not ms:return {():1}
    v=ms[0]
    ans=Counter()
    for m,c in expand(n,f,ms[1:]).items():
        if len(m)<n:
            ans[tuple(sorted(m+(v,)))] += (n-len(m))*c
        for j,w in enumerate(m):
            if sum(w)+sum(v)<=f:
                u=tuple(x+y for x,y in zip(v,w))
                ans[tuple(sorted(m[:j]+(u,)+m[j+1:]))]+=c
    return dict(ans)

@cache
def rising(s,d):
    return prod(s+i for i in range(d))

def dual(n,f,V,s):
    """Multiply the pairing by n! (fs)_f^n to clear denominators."""
    ans={}
    for i,row in enumerate(V):
        for mon,c in row.items():
            m=tuple(sorted(x[1:] for x in mon if any(x[1:])))
            norm=factorial(n-len(m))*fact(Counter(m).values())
            norm*=rising(f*s,f)**(n-len(m))
            norm*=prod(fact(x)*rising(f*s+sum(x),f-sum(x)) for x in m)
            ans.setdefault(m,{})[i]=c*norm
    return ans

def eval_row(n,f,ms,dual):
    d=Counter()
    for m,z in expand(n,f,ms).items():
        for i,val in dual.get(m,{}).items():
            d[i]+=z*val
    return {i:v for i,v in d.items() if v}

def forms(a,b,P,V,W,parameters):
    # weights h_m are positive apart from the power s^length.
    left={s:dual(a,b,V,s) for s in parameters}
    right={s:dual(b,a,W,s) for s in parameters}
    matrices={s:[[Q(0)]*len(W) for _ in V] for s in parameters}
    tangent=[[Q(0)]*len(W) for _ in V]
    terms=0
    for m in multisets(P,a):
        h=Q(1,fact(Counter(m).values()))
        for v in m:h*=Q(factorial(sum(v)-1),fact(v))
        for s in parameters:
            u=eval_row(a,b,m,left[s])
            v=eval_row(b,a,m,right[s])
            t=h*s**len(m)
            for i,z in u.items():
                for j,w in v.items():
                    matrices[s][i][j]+=t*z*w
                    if s==-1:
                        tangent[i][j]-=len(m)*t*z*w
        terms+=1
    return matrices,tangent,terms

def rank(A):
    piv={}
    for row in A:
        for j,y in piv.items():
            if row[j]:row=[v-row[j]*w for v,w in zip(row,y)]
        if any(row):
            i=next(i for i,v in enumerate(row) if v)
            piv[i]=[Q(v,row[i]) for v in row]
    return len(piv)

def test(a,b,P,params=(-1,1,2)):
    lam=(a*b-sum(P),)+P
    assert lam[0]>=P[0]
    _,V=highest(a,b,lam)
    _,W=highest(b,a,lam)
    if not V:return
    assert W
    A,B,t=forms(a,b,P,V,W,params)
    ranks=[rank(A[s]) for s in params]
    print((a,b),lam,'dimensions',len(V),len(W),'features',t,'parameters',params,'ranks',ranks,flush=True)
    if a==b==5 and P==(7,2,2):
        assert ranks[0]==3 and len(V)==4
        assert A[-1]==[list(col) for col in zip(*A[-1])]
        # In a basis of the two kernels, the derivatives of either metric drop out.
        C=A[-1]
        big=[x+y for x,y in zip(C,B)]+[[0]*len(W)+y for y in C]
        print('first derivative from kernel to cokernel, rank',rank(big)-2*rank(C))
    expand.cache_clear()
    return ranks

if __name__=='__main__':
    for a,b,P in [(2,6,(6,)),(3,4,(4,)),(3,5,(6,1)),(3,5,(6,3)),
                  (3,6,(6,6)),(4,6,(7,1)),(4,5,(6,3,2)),(5,5,(7,2,2))]:
        test(a,b,P)
