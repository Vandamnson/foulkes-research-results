"""Check averaged central logarithms on every small irreducible, and profile bounds."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import permutations
from math import comb, factorial, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"absolute-rows"))
from classes import character, parts, class_size, scalar


def children(shape):
    for i,x in enumerate(shape):
        if i+1==len(shape) or shape[i+1]<x:
            yield shape[:i]+((x-1,) if x>1 else ())+shape[i+1:]


@cache
def degree(shape):
    return character(shape,(1,)*sum(shape))


@cache
def restrict(shape,L):
    if sum(shape)<=L:
        return Counter({shape:1})
    return sum((restrict(nu,L) for nu in children(shape)), Counter())


def cells(shape):
    return Counter(j-i for i,l in enumerate(shape) for j in range(l))


def averaged(shape,L):
    # Coefficients of log(1+content/B) in the averaged log on this type.
    out=Counter()
    for nu,m in restrict(shape,L).items():
        for k,c in cells(nu).items():
            out[k]+=Q(c*m*degree(nu),degree(shape))
    assert sum(out.values())==min(sum(shape),L)
    return out


def check():
    edges=characters=hooks=0
    for n in range(1,9):
        for shape in parts(n,n):
            for B in (10, 23):
                y=scalar(shape,{k:Q(1,B**(k-1)) for k in range(1,n+1)})
                assert y==prod(Q(B+i,B)**c for i,c in cells(shape).items())
                hooks+=1
            for L in range(1,n+1):
                for type0 in parts(L,L):
                    assert character(shape,type0+(1,)*(n-L))==sum(
                        m*character(nu,type0) for nu,m in restrict(shape,L).items())
                    characters+=1
                x=averaged(shape,L)
                for child in children(shape):
                    z=averaged(child,L)
                    # Two individual deletions via a common (L-1)-subset.
                    assert sum(abs(x[k]-z[k]) for k in x.keys()|z.keys())<=2
                    edges+=1
    print("Hook factorizations, subgroup character tests, deletion bounds",hooks,characters,edges)


def cycles(p):
    seen=set()
    out=[]
    for i in range(len(p)):
        if i in seen:
            continue
        k=0
        while i not in seen:
            k+=1
            seen.add(i)
            i=p[i]
        out.append(k)
    return tuple(sorted(out,reverse=True))


def profiles():
    ntypes=total=tests=0
    for n in range(1,9):
        tab=Counter(cycles(p) for p in permutations(range(n)))
        assert sum(tab.values())==factorial(n)
        assert tab==Counter({p:class_size(p) for p in parts(n,n)})
        total+=sum(tab.values())
        ntypes+=len(tab)
        for B in (Q(3,2),Q(5),Q(11)):
            for C in (1,2,3):
                actual=sum(m*C**(n-p.count(1))*B**(len(p)-n) for p,m in tab.items())
                bound=prod(1+i*C*C/B for i in range(n))
                assert actual<=bound
                if C==1:
                    assert actual==bound
                tests+=1
    print("Cycle types, permutations, weighted comparisons",ntypes,total,tests)


if __name__=="__main__":
    check()
    profiles()
