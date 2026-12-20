"""Check the geometric-series estimate and actual scaled transfer columns for variable L."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import comb,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"several-free-slots"))
from blocks import derivative,falling
assert __debug__


def estimate(L,a,p,g):
    w=16*L*L
    rho=Q(p,a)
    B=rho/(4*L)+sum(Q(w**(i-1)*comb(p,i),comb(a,i)) for i in range(2,p+1))
    assert 1<=p<=L and a>=16*L**3*(4*L+1) and g<=a
    assert B<=rho/(4*L)+w*rho*rho/(1-w*rho)<=rho/(2*L)
    assert g*B<=Q(1,2)
    return B


def direct(L,p,g,cap):
    a=16*L**3*(4*L+1)
    B=estimate(L,a,p,g)
    weight=16*L*L
    def wt(P):
        return prod(Q(1,weight*comb(a,sum(t))) for t in P if sum(t))
    labels=[(j,i-j) for i in range(cap+1) for j in range(i+1)]
    n=0
    worst=Q(0)
    # Use (1+B)^g <= 1/(1-gB) for the individual comparisons.
    # Strict dominance itself is checked directly on every tested column.
    for P in combinations_with_replacement(sorted(labels),p):
        if sum(map(sum,P))>cap:
            continue
        col=derivative(P,a,g)
        scale=wt(P)*prod(falling(a+g-sum(t),g) for t in P)
        diag=col[P]*wt(P)/scale
        total=sum(c*wt(R) for R,c in col.items())/scale
        r=sum(sum(t)==1 for t in P)
        base=sum(Q(comb(g,j)*falling(r,j),a**j) for j in range(min(r,g)+1))
        assert base<=diag<=total<=base/(1-g*B)
        assert total<2*diag
        worst=max(worst,(total-diag)/diag)
        n+=1
    print("L p a g cap",L,p,a,g,cap,"columns",n,"max ratio",worst,flush=True)


if __name__=="__main__":
    count=0
    for L in range(2,48):
        for p in range(1,L+1):
            a=16*L**3*(4*L+1)
            for A in (a,a+17,10*a):
                estimate(L,A,p,A-1)
                count+=1
    print("estimates",count,flush=True)
    for args in [(2,2,64,4),(3,3,100,4),(4,4,95,3),(5,4,18,4),
                 (6,3,9,6),(7,6,10,3)]:
        direct(*args)
