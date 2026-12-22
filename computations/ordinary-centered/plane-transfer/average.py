"""Equation (4) on symmetrized monomial orbits, using exact coefficients."""
from collections import Counter
from functools import cache
from itertools import permutations
from math import prod
from random import Random
from ranks import multisets,transferred,powers,subtract

assert __debug__

def parity(A):
    return (-1)**sum(x>y for i,x in enumerate(A) for y in A[i+1:])

def combine(out,items,c):
    for k,v in items.items():
        out[k]+=v*c
        if not out[k]:
            del out[k]

@cache
def delta(M,alternating):
    # Input and output orbits use normalized symmetrization, respectively
    # alternation. The list M is sorted. Each application reverses symmetry.
    a=len(M)
    out=Counter()
    for order in permutations(range(a)):
        c=prod(m[r] for m,r in zip(M,order))
        if not c:
            continue
        N=tuple(tuple(j-(i==r) for i,j in enumerate(m)) for m,r in zip(M,order))
        if not alternating:
            if len(set(N))<a:
                continue
            c*=parity(N)
        out[tuple(sorted(N))]+=c*parity(order)
    return {k:v for k,v in out.items() if v}

@cache
def square(M):
    out=Counter()
    for N,c in delta(M,False).items():
        combine(out,delta(N,True),c)
    return dict(out)

def strip(G):
    out=Counter()
    for (u,N),c in G.items():
        for Q,v in square(N).items():
            out[u,Q]+=c*v
    return {k:v for k,v in out.items() if v}

def compare(M):
    rhs=Counter()
    for N,c in square(M).items():
        combine(rhs,transferred(N),c)
    before=transferred(M)
    assert strip(before)==rhs
    # Sum over the a+1 choices, retaining multiplicity even for equal words.
    averaged=Counter()
    for (u,N),c in before.items():
        Y=(u,)+N
        for i,y in enumerate(Y):
            averaged[y,tuple(sorted(Y[:i]+Y[i+1:]))]+=c
    assert strip(averaged)==rhs
    return int(bool(rhs)),int(any(averaged[k]!=v for k,v in before.items()))

def check(a):
    X=list(multisets(a,a,a+1,(a+1,)*a))
    rng=Random(1000+a)
    A=powers(a,a+1)
    tests=X+[tuple(sorted(rng.choices(A,k=a))) for _ in range(35)]
    full,changed=map(sum,zip(*(compare(M) for M in tests)))
    assert full and changed
    print('a',a,'balanced orbits',len(X),'extra words',35,
          'nonzero after two determinants',full,'changed by sum',changed,flush=True)

if __name__=='__main__':
    for a in range(2,5):
        check(a)
