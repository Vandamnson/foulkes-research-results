"""Rank of the single mixed placement. Retain the ordered omissions."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plane-transfer'))
from ranks import derivative,multisets,rank,prime
assert __debug__

def add(v,w):
    return tuple(a+b for a,b in zip(v,w))

def inv(v):
    return sum(x>y for i,x in enumerate(v) for y in v[i+1:])

# In group coinvariants for the common positions, sorting a residual
# monomial records its sign. The two exceptional positions stay ordered.
@cache
def shared(M,alt):
    zero=(0,)*len(M[0])
    state={(zero,zero,()):1}
    for m in M:
        out=Counter()
        for (u,w,Z),c in state.items():
            for r,l,p in derivative(m):
                for s,y,q in derivative(l):
                    if alt and y in Z:continue
                    sign=(-1)**sum(z>y for z in Z) if alt else 1
                    out[add(u,r),add(w,s),tuple(sorted(Z+(y,)))]+=sign*p*q*c
        state={k:v for k,v in out.items() if v}
    return state

def column(M,alt):
    ans=Counter()
    for i,m in enumerate(M):
        for j,n in enumerate(M):
            if i==j:continue
            rest=tuple(k for k in range(len(M)) if k!=i and k!=j)
            c=(-1)**inv((i,j)+rest) if alt else 1
            H=shared(tuple(M[k] for k in rest),alt)
            for r,x,p in derivative(m):
                for s,y,q in derivative(n):
                    for (u,w,Z),v in H.items():
                        ans[x,y,add(u,r),add(w,s),Z]+=c*p*q*v
    return {k:v for k,v in ans.items() if v}

def check(d,wt):
    alt=(d-1)%2
    n=d+2
    assert sum(wt)==d*n
    X=[M for M in multisets(n,len(wt),d,wt) if not alt or len(set(M))==n]
    assert X
    cols=[column(M,alt) for M in X]
    r=rank(cols)
    print('degree',d,'alternating',alt,'weight',wt,'inputs',len(X),
          'rank mod',prime,r,flush=True)
    if d>=3:assert r==len(X)
    else:assert r<len(X)
    shared.cache_clear()

if __name__=='__main__':
    for d,w in [(1,(2,1)),(2,(2,2,2,2)),(3,(8,7)),(3,(5,5,5)),
                (3,(8,4,2,1)),(4,(13,6,5)),(4,(15,4,3,2)),
                (5,(18,17)),(5,(30,3,2)),(6,(31,11,6)),(7,(32,31))]:
        check(d,w)
