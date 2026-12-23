"""Optimize the numerical lower bound over a relaxation of all matrix ranks."""
import sys
from pathlib import Path
from itertools import product
from functools import cache
from math import comb
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-pairs"))
from terms import M, G, add, Counter, subset, mul
from increments import degree
assert __debug__


@cache
def contribution(a,b,K,m,r,x):
    if x<0 or m>b:
        return 0
    if r:
        val = M(a,b,m,r,K).get(x,0)
    else:
        def coeff(n):
            P = G(K-1,n-m)
            return P[x] if x<len(P) else 0
        val = coeff(b)-coeff(a)
    assert val>=0
    return val


def pieces(S,T,A,B,f,g,h):
    # Source z=0 at m, target z=2 at m+1. Each item is
    # (multiplicity, order K, effective site increment from m,
    #  offset increment from d, number of orders already used).
    assert 0<=A<=S and 0<=B<=T
    assert 0<=f<=min(S,T-B) and 0<=g<=min(S-A,T) and 0<=h<=min(f,g)
    # ker f
    yield S-f,2,0,0,0
    yield f,3,0,0,0
    # ker theta
    yield S-A-g,2,1,1,1
    yield g-h,3,1,1,1
    yield h,4,1,1,1
    # coker theta
    yield T-B-f,2,1,2,0
    yield f-h,3,2,4,1
    yield h,4,3,7,2
    # coker g
    yield T-g,2,2,3,1
    yield g,3,3,5,2


def ranks(S,T,mid,mid1,fast):
    C = min(S,T)
    if not fast:
        for A in range(min(S,mid1)+1):
            for B0 in range(min(T,mid)+1):
                for f in range(min(S,T-B0)+1):
                    for g in range(min(S-A,T)+1):
                        for h in range(min(f,g)+1):
                            yield A,B0,f,g,h
        return
    # The objective is linear. At fixed h optimize independently over
    # (A,g) and (B0,f). The only breakpoints occur at S-mid1 and T-mid.
    cuts = {0,C}|{x for x in (S-mid1,T-mid) if 0<=x<=C}
    for h in sorted(cuts):
        for f,g in product(sorted(x for x in cuts if x>=h),repeat=2):
            for A,B0 in product({0,min(S-g,mid1)},{0,min(T-f,mid)}):
                yield A,B0,f,g,h


def lower(a,b,L,v,d,B,inc,fast=False):
    r = v+1
    def val(K,m0,off,t):
        return contribution(a,b,K,m0,r-t,B-d-off)
    minimum = maximum = independent = 0
    choices = 0
    for m in range(L-1,b+1):
        # Include the leftmost target even though there is no corresponding source.
        S,T = inc.get((0,m),0),inc.get((2,m+1),0)
        mid,mid1 = inc.get((1,m),0),inc.get((1,m+1),0)
        independent += S*val(1,m,0,0)+T*val(1,m+1,2,0)+mid*val(1,m,1,0)
        options = []
        # A and B0 are the d1 ranks out of (0,m) and (1,m).
        for A,B0,f,g,h in ranks(S,T,mid,mid1,fast):
            value = ((mid1-A)*val(2,m+1,1,0)+(mid-B0)*val(2,m+1,2,1))
            for mult,K,l,w,t in pieces(S,T,A,B0,f,g,h):
                value += mult*val(K,m+l,w,t)
            options.append(value)
        choices += len(options)
        minimum += min(options)
        maximum += max(options)
    assert maximum==independent
    return minimum,maximum,choices


def increments(L,b,v,h,nu):
    inc = {}
    for z in range(3):
        rho = tuple(x-1 for x in nu[:v])+(h+z,)+nu[v:]
        for m in range(L,b+1):
            delta = degree(m,rho)-degree(m-1,rho)
            assert delta>=0
            inc[z,m] = delta
    return inc


def main():
    print("L a b B S T difference minimum independent local_rank_choices")
    n = 0
    for L in (12,13,14):
        nu = (5,)+(2,)*(L-3)
        inc = increments(L,L+5,1,2,nu)
        for u,B in product((3,4),(5,6)):
            a,b = L+u,L+u+1
            S,T = (degree(n,(B,)+nu) for n in (a,b))
            low,independent,options = lower(a,b,L,1,1,B,inc)
            assert (low,independent)==lower(a,b,L,1,1,B,inc,True)[:2]
            print(L,a,b,B,S,T,T-S,low,independent,options)
            assert 0<=low<=T-S<independent
            if u==4 and B==5:
                assert low==T-S==0 and independent==1
            n += 1
    print("forced interaction examples",n)


if __name__=="__main__":
    main()
