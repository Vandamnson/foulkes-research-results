"""Differentiate ordered donors, symmetrize, and test the scaled columns exactly."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import comb,prod
assert __debug__


def weight(P,a):
    return prod(Q(1,9*comb(a,sum(u))) for u in P if sum(u))


def derivative(P,a,g):
    # Each donor has first count b-red-blue. Keep red and blue in each slot.
    # In stages already performed, the total donor degree decreases by one.
    p=len(P)
    states=Counter({(P,()):1})
    for step in range(g):
        ready=Counter()
        for (V,U),c in states.items():
            ready[V,U,(0,0)]+=c
        for i in range(p):
            nxt=Counter()
            for (V,U,o),c in ready.items():
                v=V[i]
                first=a+g-step-sum(v)
                if first:
                    nxt[V,U,o]+=first*c
                for j in range(2):
                    if v[j]:
                        new=tuple(v[k]-(k==j) for k in range(2))
                        to=tuple(o[k]+(k==j) for k in range(2))
                        nxt[V[:i]+(new,)+V[i+1:],U,to]+=v[j]*c
            ready=nxt
        states=Counter()
        for (V,U,o),c in ready.items():
            Z=tuple(sorted(U+(o,))) if sum(o) else U
            if len(Z)<=p:
                states[V,Z]+=c
    col=Counter()
    for (V,U),c in states.items():
        R=tuple(sorted(V+U))
        if not U or not sum(R[len(U)-1]):
            col[R[len(U):]]+=c
    return col


def falling(a,g):
    return prod(range(a-g+1,a+1))


def check(a,p,g,cap):
    assert a>=36*p and p*g<=a
    vals=[(i,s-i) for s in range(cap+1) for i in range(s+1)]
    rho=Q(p,a)
    B=rho/3+sum(Q(9**(h-1)*comb(p,h),comb(a,h)) for h in range(2,p+1))
    assert B<=2*rho/3 and (1+B)**g<2
    n=0; worst=Q()
    for P in combinations_with_replacement(sorted(vals),p):
        if sum(map(sum,P))>cap:
            continue
        col=derivative(P,a,g)
        scale=prod(falling(a+g-sum(u),g) for u in P)*weight(P,a)
        diag=col[P]*weight(P,a)/scale
        total=sum(v*weight(R,a) for R,v in col.items())/scale
        r=sum(sum(u)==1 for u in P)
        D=sum(Q(comb(g,h)*falling(r,h),a**h) for h in range(min(r,g)+1))
        assert D<=diag<=total<=D*(1+B)**g
        assert total<2*diag
        worst=max(worst,(total-diag)/diag)
        n+=1
    print("a p g cap",a,p,g,cap,"columns",n,"max off-diagonal/diagonal",worst,flush=True)


if __name__=="__main__":
    for a,p,g,cap in [(36,1,9,1),(72,2,7,4),(108,3,3,6),(144,4,2,5),(108,3,14,3)]:
        check(a,p,g,cap)
