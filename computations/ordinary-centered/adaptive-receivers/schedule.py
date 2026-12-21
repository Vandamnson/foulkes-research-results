"""Finite schedules in (4). All steps here are rational, including the last remainder."""
from fractions import Fraction as Q
from functools import lru_cache
from math import ceil
assert __debug__


def c(p):
    return p*(p+1)


def rt(L):
    C=c(L)
    N=[0,4*L+2]
    for p in range(2,L+1):
        N.append(C+L*(C+sum(2*C+N[j] for j in range(1,p))))
    return C+N[L]


def choices(p,u,H,eta=Q(5,4)):
    """Return pairs (endpoint,length), in increasing order."""
    assert p>=2 and min(u,H,eta)>0
    step=eta*H/(p-1+eta)
    n=ceil(u/step)
    start=u-(n-1)*step
    assert 0<start<=step<H
    for i in range(n):
        yield start+i*step,step if i else start


@lru_cache(maxsize=None)
def cost(p,rho,eta=Q(5,4)):
    assert p>=1 and isinstance(rho,Q) and rho>0
    if p==1:
        return 4+2*ceil(rho)
    out=2*c(p)
    for v,dt in choices(p,rho,Q(1),eta):
        out+=p*c(p)+sum(cost(j,v/(1-dt),eta) for j in range(1,p))
    return out


def maximum(L,rho=Q(1),eta=Q(5,4)):
    return max(cost(p,rho,eta) for p in range(1,L+1))


if __name__=="__main__":
    print("L  RT  8L*5^L  rational D for gap/reserve = 1, 3/4, 1/2, 1/4")
    for L in range(2,11):
        values=[maximum(L,Q(i,4)) for i in (4,3,2,1)]
        print(L,rt(L),8*L*5**L,*values,flush=True)
        assert 2*c(L)<=values[0]<rt(L)
        cost.cache_clear()
