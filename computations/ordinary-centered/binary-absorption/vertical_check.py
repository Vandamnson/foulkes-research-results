"""Exact checks for the weighted Vandermonde identity and vertical-strip comparison."""
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import factorial,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'common-roots'))
from cluster import parts
from full import strips


def delta(b):
    return prod(x-y for i,x in enumerate(b) for y in b[i+1:])


@cache
def hooks(nu):
    return tuple(width-j+sum(x>=j for x in nu[i:])
                 for i,width in enumerate(nu) for j in range(1,width+1))


def bottom(nu):
    return sum(i*x for i,x in enumerate(nu,1))


@cache
def spec(nu,q):
    return q**bottom(nu)/prod(1-q**d for d in hooks(nu))


def rhs(rho,v):
    # Select v indices in decreasing order.
    value=[1]+[0]*v
    for x in reversed(rho):
        for k in range(v,0,-1):
            value[k]+=value[k-1]*(x+k-1)
    return value[v]


def test(nu,pad,radii):
    s=len(nu)+pad
    rho=nu+(0,)*pad
    b=tuple(x+s-i for i,x in enumerate(rho,1))
    den=delta(b)
    W=[0]*(s+1)
    direct=[[0]*(s+1) for q in radii]
    for mu,j in strips(nu):
        c=tuple(x+s-i for i,x in enumerate(mu+(0,)*(s-len(mu)),1))
        W[j]+=delta(c)*prod(x for x,y in zip(b,c) if x!=y)
        for i,q in enumerate(radii):
            direct[i][j]+=spec(mu,q)
    for v,x in enumerate(W):
        assert x==den*rhs(rho,v)
        assert x*factorial(v)<=den*(sum(nu)+s*s)**v
        if s<=7:
            explicit=sum(prod(rho[j]+v-k-1 for k,j in enumerate(sub))
                         for sub in combinations(range(s),v))
            assert x==den*explicit
    for i,q in enumerate(radii):
        for v,y in enumerate(direct[i]):
            # Replace -log(q) by the smaller 1-q for the removed denominators.
            assert y*den*q**(2*s*s)<=spec(nu,q)*W[v]*(1-q)**v
    return len(W),len(strips(nu))


def product(limit,weights):
    v=[1]+[0]*limit
    for d in weights:
        for i in range(d,len(v)):
            v[i]+=v[i-d]
    return v


def finite():
    labels=[(1,)*12,(3,)*6,(4,4,3,2,1),(6,5,3,1,1,1),(8,6,1,1),(9,)]
    upper=250
    count=positive=0
    for rho in labels:
        s=len(rho)
        B=4*(sum(rho)+s*s)
        right=product(upper+B, list(range(2,upper+B+1))+list(hooks(rho)))
        left=[0]*(upper+1)
        for beta,v in strips(rho):
            for mu,l in strips(beta):
                z=product(upper,list(range(1,upper+1))+list(hooks(mu)))
                for j in range(bottom(mu),upper+1):
                    left[j]+=z[j-bottom(mu)]
        for j,x in enumerate(left):
            assert j+B>=bottom(rho)
            y=right[j+B-bottom(rho)]
            assert x<=y
            count+=1
            positive+=x>0
    print('finite grade comparisons',count,'with positive left side',positive)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    total=npart=rat=choices=0
    for n in range(19):
        for nu in parts(n):
            npart+=1
            for pad in (0,2):
                rad=[Fraction(9,10),Fraction(63,64)] if n<=13 else []
                m,k=test(nu,pad,rad)
                total+=m
                rat+=m*len(rad)
                choices+=k
    print('partitions',npart,'weighted sums',total,'strip choices',choices,'rational bounds',rat)
    finite()

