"""The list induction at the base of the jet argument, including a single mark."""
from fractions import Fraction as Q
from math import comb,prod
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"several-free-slots"))
from blocks import derivative,falling
assert __debug__


def transitions(L):
    p0=0
    for p in range(1,L+1):
        def b(l,v):
            return p*(p+1)-l*(l+1)+v
        for l in range(p+1):
            for v in range(l*l+1):
                assert 0<=b(l,v)<=p*(p+1)
                for j in range(p-l+1):
                    h=l+j
                    for n1 in range(j*h+1):
                        for combined in range(v+1):
                            w=v+n1-combined
                            assert 0<=w<=h*h
                            assert b(l,v)-b(h,w)>=j+combined
                            if j+combined:
                                assert h>l or (h==l and w<v)
                            else:
                                assert h==l and w==v
                            p0+=1
    return p0


def weights(L,p,g,cap):
    a=16*L**3*(4*L+1)
    assert cap<=p*p
    omega=16*L**2
    lists=[(i,n-i) for n in range(cap+1) for i in range(n+1)]
    def scale(P):
        return prod(Q(1,omega*comb(a,sum(t))) for t in P if sum(t))
    checked=0
    for P in combinations_with_replacement(sorted(lists),p):
        if sum(map(sum,P))>cap:
            continue
        row=derivative(P,a,g)
        base=prod(falling(a+g-sum(t),g) for t in P)
        diag=Q(row[P],base)
        scaled=sum(Q(v,base)*scale(W)/scale(P) for W,v in row.items())
        singletons=sum(sum(t)==1 for t in P)
        simple=sum(Q(comb(g,i)*falling(singletons,i),a**i)
                   for i in range(min(g,singletons)+1))
        rho=Q(p,a)
        r=rho/(4*L)+sum(Q(omega**(i-1)*comb(p,i),comb(a,i)) for i in range(2,p+1))
        assert simple<=diag<=scaled<2*diag
        assert r<=rho/(2*L) and g*r<=Q(1,2)
        assert scaled<=simple/(1-g*r)
        checked+=1
    return checked


if __name__=="__main__":
    print("list transitions",transitions(10))
    for args in [(2,1,11,1),(2,2,7,4),(3,3,3,9),(4,4,7,4)]:
        print("L p gap cap",*args,"columns",weights(*args))
