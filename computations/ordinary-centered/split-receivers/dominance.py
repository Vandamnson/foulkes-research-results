"""Check the new scaling by direct ordered transfers, including p*g>2*a."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import prod,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'several-free-slots'))
from blocks import derivative,falling
assert __debug__


def test(a,p,g,cap):
    assert a>=684*p and p*g<=3*a
    def wt(P):
        return prod(Q(1,36*comb(a,sum(t))) for t in P if sum(t))
    rho=Q(p,a)
    B=rho/6+sum(Q(36**(k-1)*comb(p,k),comb(a,k)) for k in range(2,p+1))
    assert B<=rho/6+36*rho*rho/(1-36*rho)<=2*rho/9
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
    for args in [(1368,2,1400,4),(2052,3,1450,3),(2736,4,1550,3),
                 (3420,5,1500,2),(2052,3,9,6),(4104,6,2052,2)]:
        test(*args)
