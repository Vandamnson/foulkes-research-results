"""Rank of the squarefree contraction after projection to products of minors."""
from fractions import Fraction
from functools import cache
from itertools import combinations,combinations_with_replacement,permutations,product,groupby
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'site-differentiation'))
from differential import insert

assert __debug__

def dimension(n,heights):
    shape=[sum(c>i for c in heights) for i in range(n)]
    result=prod(Fraction(shape[i]-shape[j]+j-i,j-i) for i,j in combinations(range(n),2))
    assert result.denominator==1
    return int(result)

@cache
def minor(sites):
    # A monomial is a sorted tuple of (row,site) pairs.
    return tuple((tuple(enumerate(p)),
                  (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:]))
                 for p in permutations(sites))

@cache
def cartan(factors):
    p={}
    for batch in product(*(minor(t) for t in factors)):
        v=tuple(sorted(sum((a for a,b in batch),())))
        p[v]=p.get(v,0)+prod(b for a,b in batch)
    return p

def contraction(columns,I):
    output={}
    for assignment in permutations(I):
        if not all(i in t for i,t in zip(assignment,columns)):
            continue
        sign=(-1)**sum(t.index(i) for i,t in zip(assignment,columns))
        factors=tuple(sorted(tuple(j for j in t if j!=i)
                      for i,t in zip(assignment,columns)))
        for v,c in cartan(factors).items():
            output[v]=output.get(v,0)+sign*c
    return {v:c for v,c in output.items() if c}

def rank(n,N,heights):
    groups=[tuple(combinations_with_replacement(combinations(range(n),d+1),len(list(block))))
            for d,block in groupby(heights)]
    bank={}
    target=dimension(n,heights)
    for I in combinations(range(N),len(heights)):
        for family in product(*groups):
            row=contraction(sum(family,()),I)
            if row:
                insert(bank,row)
                if len(bank)==target:
                    return target
    return len(bank)

def check(n,N,heights,full):
    d=dimension(n,heights)
    r=rank(n,N,heights)
    assert r<=d
    assert (r==d)==full
    assert full==(N>=len(heights)+max(heights))
    if not full:
        assert len(set(heights))==1 and N+1==len(heights)+max(heights)
    print('n N',n,N,'columns',heights,'rank',r,'dimension',d,flush=True)
    cartan.cache_clear()

if __name__=='__main__':
    for h,d in ((1,2),(2,1),(2,2),(2,3),(3,1),(3,2),(4,1)):
        heights=(d,)*h
        check(h+d,h+d,heights,True)
        check(h+d,h+d-1,heights,False)
    for n,N,heights in ((4,4,(2,1)),(5,4,(2,2)),(5,5,(3,1)),
                        (5,5,(2,2,1)),(5,5,(2,1,1)),(6,5,(3,2))):
        check(n,N,heights,True)
