"""Check the new scaling by direct ordered transfers, including p*g>a."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import prod,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'several-free-slots'))
from blocks import derivative,falling
assert __debug__


def test(a,p,g,cap):
    assert a>=208*p and p*g<=2*a
    def wt(P):
        return prod(Q(1,16*comb(a,sum(t))) for t in P if sum(t))
    rho=Q(p,a)
    B=rho/4+sum(Q(16**(k-1)*comb(p,k),comb(a,k)) for k in range(2,p+1))
    assert B<=rho/4+16*rho*rho/(1-16*rho)<=rho/3
    assert (1+B)**g<2
    pts=sorted((j,i-j) for i in range(cap+1) for j in range(i+1))
    worst=Q(0); n=0
    for P in combinations_with_replacement(pts,p):
        if sum(map(sum,P))>cap:
            continue
        col=derivative(P,a,g)
        s=prod(falling(a+g-sum(t),g) for t in P)*wt(P)
        d=col[P]*wt(P)/s
        total=sum(c*wt(R) for R,c in col.items())/s
        r=sum(sum(t)==1 for t in P)
        T=sum(Q(comb(g,j)*falling(r,j),a**j) for j in range(min(r,g)+1))
        assert T<=d<=total<=T*(1+B)**g<2*d
        worst=max(worst,(total-d)/d)
        n+=1
    print("a p g cap",a,p,g,cap,"columns",n,"maximum ratio",worst,flush=True)


if __name__=="__main__":
    for args in [(416,2,300,4),(432,2,288,4),(624,3,280,3),(832,4,240,3),
                 (1040,5,225,2),(624,3,5,6)]:
        test(*args)
