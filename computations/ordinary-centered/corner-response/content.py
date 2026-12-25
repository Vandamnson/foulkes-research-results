"""Exact tests on the family where the two-term correction is exact."""
from collections import Counter
from fractions import Fraction as Q
from math import factorial,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from full import chi,classes
from cluster import parts
from functools import cache
assert __debug__


@cache
def Z(lam,L):
    # exp(sum q_k/(k L^(k-1))). Compute via the character table.
    n=sum(lam)
    return Q(factorial(n),chi(lam,(1,)*n))*sum(
        Q(chi(lam,t),z*L**(n-len(t))) for t,z in classes(n))


def check():
    cnt=Counter()
    for n in range(1,11):
        for lam in parts(n):
            for L in (11,20,43):
                u=Z(lam,L)
                assert u==prod(1+Q(j-i,L) for i,k in enumerate(lam) for j in range(k))
                cnt["Schur specializations"]+=1
                for i,k in enumerate(lam):
                    if i+1<len(lam) and lam[i+1]==k:
                        continue
                    c=k-1-i
                    child=tuple(v for v in lam[:i]+(k-1,)+lam[i+1:] if v)
                    assert u/Z(child,L)==1+Q(c,L)
                    cnt["edge ratios"]+=1
                    cnt["negative content"]+=c<0
                    cnt["positive content"]+=c>0
    for L in range(6,55):
        for v in range(1,L):
            x,y=Q(v,L+v),Q(v,L-v)
            # The fixed-count first-power product has L independent draws.
            assert L*x/(1-x)==L*y/(1+y)==v
            R=lambda u: Q(u,1)/(1+Q(u,L))
            assert L*x==R(v) and L*y==-R(-v)
            cnt["opposite-sign pairs"]+=1
            for w in range(max(1,v-5),v):
                assert R(w)<R(v)
                assert -R(-w)< -R(-v)
                cnt["ordinary raw width reaches row center"]+=w>=L*x
                cnt["ordered corrected row and height pairs"]+=1
    for k,v in sorted(cnt.items()):
        print(k,v)
        assert v>0


if __name__=="__main__":
    check()
