"""Both minor identities on labeled monomials. No orbit or wedge normalization."""
from collections import Counter
from functools import cache
from itertools import product, permutations
from math import prod
from random import Random
assert __debug__

def sparse(C):
    return {k:v for k,v in C.items() if v}

def add(F,G):
    c=Counter(F)
    c.update(G)
    return sparse(c)

def transfer(F,i,j):
    out=Counter()
    for M,c in F.items():
        for k,t in enumerate(M[j]):
            if t:
                N=list(M)
                N[i]=tuple(e+(s==k) for s,e in enumerate(M[i]))
                N[j]=tuple(e-(s==k) for s,e in enumerate(M[j]))
                out[tuple(N)]+=t*c
    return sparse(out)

def extract(F,donors):
    for j in donors:
        F=transfer(F,0,j)
    return F

@cache
def orders(h):
    return [(p,(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:]))
            for p in permutations(range(h))]

def minor(F,slots):
    out=Counter()
    for M,c in F.items():
        for p,sign in orders(len(slots)):
            v=c*sign*prod(M[i][k] for i,k in zip(slots,p))
            if v:
                N=list(M)
                for i,k in zip(slots,p):
                    N[i]=tuple(e-(s==k) for s,e in enumerate(M[i]))
                out[tuple(N)]+=v
    return sparse(out)

def test(M,r):
    d=len(M)-1
    J=tuple(range(1,r+2))
    y=J[-1]
    Z=tuple(range(r+2,d+2))
    F={((0,)*d,)+M:1}
    H=extract(F,range(1,d+2))
    f=minor(F,(y,)+Z)
    A=extract(f,Z+J[:-1])
    assert minor(H,(y,)+Z)==transfer(A,0,y)
    S={}
    for x in J:
        other=tuple(j for j in J if j!=x)
        S=add(S,extract(minor(F,(x,)+Z),Z+other))
    assert minor(H,(0,)+Z)==S
    return int(bool(A)),int(bool(S)),int(bool(transfer(A,0,y)))

def power(d,h):
    if h==1:
        yield (d,)
    else:
        for i in range(d+1):
            for y in power(d-i,h-1):
                yield (i,)+y

if __name__=='__main__':
    rng=Random(27829)
    for d,r,n in [(2,1,0),(3,1,0),(4,1,55),(5,1,12),(3,2,50),(4,2,30),(4,3,10)]:
        xs=list(power(d,d))
        if n:
            inputs=[tuple(rng.choices(xs,k=d+1)) for i in range(n)]
        elif d==2:
            inputs=list(product(xs,repeat=d+1))
        else:
            inputs=[(x,y,z,w) for x in xs for y in xs for z in xs for w in xs]
        v=list(map(sum,zip(*(test(M,r) for M in inputs))))
        assert min(v)>0
        print('d',d,'r',r,'inputs',len(inputs),'nonzero partial, receiver, old',*v,flush=True)
