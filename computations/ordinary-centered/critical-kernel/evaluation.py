"""Centered multiplication matrices in one weight, independent modular elimination."""
from itertools import product
from random import Random
from math import prod, isqrt, factorial
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sparse-increments'))
from increments import sites
from quotient import Eliminate,P

@cache
def partitions(u,low=()):
    if not any(u):return ((),)
    out=[]
    for m in product(*(range(t+1) for t in u)):
        if sum(m)<2 or m<low:continue
        for rest in partitions(tuple(x-y for x,y in zip(u,m)),m):
            out.append((m,)+rest)
    return tuple(out)

def columns(n,D,w):
    inputs=[]
    for u in product(*(range(x+1) for x in w)):
        if sum(u)!=D:continue
        pro=partitions(u)
        v=tuple(sorted(filter(None,u),reverse=True))
        assert len(pro)==sum(sites(v,l,2,D) for l in range(1,D//2+1))
        inputs.extend((tuple(x-y for x,y in zip(w,u)),p) for p in pro)
    return inputs

def values(n,w,inputs,seed,p):
    rng=Random(seed)
    atoms=sorted({m for _,v in inputs for m in v})
    # Coefficients of the product of linear forms are multinomial(n;h)
    # times the polarized image of x^h.  Use the monomial basis throughout,
    # so the raising operators used in bases.py intertwine this evaluation.
    norms={h:prod(factorial(i) for i in h)*pow(factorial(n),-1,p)%p for h,_ in inputs}
    while True:
        U=[tuple(rng.randrange(p) for _ in w) for i in range(n-1)]
        U.append(tuple(-sum(z)%p for z in zip(*U)))
        pol={(0,)*len(w):1}
        for v in U:
            st={}
            for t,x in pol.items():
                for i,y in enumerate(v):
                    if t[i]>=w[i]:continue
                    u=t[:i]+(t[i]+1,)+t[i+1:]
                    st[u]=(st.get(u,0)+x*y)%p
            pol=st
        power={m:sum(prod(pow(c,j,p) for c,j in zip(v,m)) for v in U)%p for m in atoms}
        yield [pol[h]*norms[h]*prod(power[m] for m in v)%p for h,v in inputs]

def wt(n,D,r):
    return (n,)+tuple((D+i)//(r-1) for i in reversed(range(r-1)))

def check(n,t,r=None):
    D=n+t
    r=r or D//2+1
    w=wt(n,D,r)
    cols=columns(n,D,w)
    count=prod(x+1 for x in w[1:])
    assert w[0]>=w[1] and t==0
    mandatory=count//2+1
    e=Eliminate()
    assert all(P%i for i in range(2,isqrt(P)+1))
    target=len(cols)-mandatory
    for j,v in enumerate(values(n,w,cols,126937+850*n+31*t,P)):
        e.add(dict(enumerate(v)))
        rank=len(e.rows)
        if rank==target or j==target+12:break
    print(n,t,r,w,P,len(cols),rank,mandatory,len(cols)-rank,flush=True)
    assert rank==target

if __name__=='__main__':
    print('n t letters weight prime columns rank forced kernel')
    for n in range(4,7):check(n,0)
