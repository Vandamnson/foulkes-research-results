"""Compare the two identities on alternating monomial words."""
from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
from math import prod
from functools import cache
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'alternating-recovery'))
from operators import (powers, add, sub, weight, steps, clean, parity, extract,
                       collapse, corrected)
assert __debug__


@cache
def marked(e,M):
    col=Counter()
    for (u,N),c in extract(M).items():
        I=(add(e,u),)+N
        if len(set(I))==len(I):
            col[tuple(sorted(I))]+=parity(I)*c
    return clean(col)


@cache
def determinant(N):
    # One fixed word. Its permutation copies give the same symmetric
    # coefficients when the input is alternating and a determinant acts.
    out=Counter()
    h=len(N)
    assert all(len(x)==h for x in N)
    for p in permutations(range(h)):
        c=prod(m[i] for m,i in zip(N,p))
        if c:
            J=tuple(tuple(x-(r==i) for r,x in enumerate(m)) for m,i in zip(N,p))
            out[J]+=parity(p)*c
    return clean(out)


@cache
def average(M):
    # The normalized ordinary transfer on a symmetrized monomial.
    v=Counter()
    for word in product(*(steps(m,1) for m in M)):
        u,N,c=zip(*word)
        T=(weight(u),)+N
        v[tuple(sorted(T))]+=prod(c)
    return clean(v)


def compare(e,M):
    # Divide both sides of (3) by (n+1)! in the normalized symmetric basis.
    x=Counter()
    y=Counter()
    for N,c in marked(e,M).items():
        for I,b in determinant(N).items():
            x[tuple(sorted(I))]+=c*b
    for I,b in determinant((e,)+M).items():
        assert not any(I[0])
        for J,k in average(tuple(sorted(I[1:]))).items():
            y[J]+=b*k
    assert clean(x)==clean(y)
    return int(bool(clean(x)))


def difference(M):
    # Return a times the marked term in (4).
    a=len(M)
    out=Counter()
    for i,x in enumerate(M):
        for j,y in enumerate(M):
            if i==j:continue
            s=(-1)**(i+j-(i<j))
            Z=tuple(m for k,m in enumerate(M) if k not in (i,j))
            for e,t,k in steps(y,1):
                for N,c in marked(e,Z).items():
                    out[add(x,t),N]+=s*k*c*a
    return clean(out)


def collapse_check(M):
    a=len(M)
    x=Counter()
    for I,c in collapse(extract(M)).items():
        x[I]+=(a+1)*c
    for I,c in collapse(corrected(M)).items():
        x[I]-=a*c
    assert clean(x)==difference(M)
    return int(bool(clean(x)))


def samples(h,d,k,limit,tag):
    A=powers(h,d)
    rng=Random(50*h+7*d+k+tag)
    from math import comb
    if comb(len(A),k)<=limit:
        yield from combinations(A,k)
    else:
        words=set()
        while len(words)<limit:
            words.add(tuple(sorted(rng.sample(A,k))))
        yield from sorted(words)


if __name__=='__main__':
    for n,count in [(1,25),(2,120),(3,50),(4,15),(5,5)]:
        h=n+1
        data=[compare(e,N) for N in samples(h,n+2,n,count,1) for e in powers(h,1)]
        print('n',n,'determinant identities',len(data),'nonzero',sum(data),flush=True)
    for a,h,count in [(3,2,20),(3,3,150),(4,3,160),(5,4,40),(6,5,5)]:
        data=[collapse_check(N) for N in samples(h,a,a,count,2)]
        print('a',a,'letters',h,'diagonal identities',len(data),'nonzero',sum(data),flush=True)
