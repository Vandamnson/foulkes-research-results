"""Exact rational checks around the estimates (5)--(7). No floating point powers."""
from fractions import Fraction as Q
from math import ceil
from schedule import c,choices,cost
assert __debug__


def entropy_power(rho):
    # F(rho)^n for rho=m/n
    m,n=rho.numerator,rho.denominator
    return (1+rho)**(m+n)/rho**m


def bounds(rho):
    """Bracket F(rho) by rationals with outward rounding."""
    value=entropy_power(rho)
    n=rho.denominator
    lo=Q(1)
    hi=4*(1+rho)
    assert lo**n<=value<=hi**n
    for _ in range(24):
        mid=(lo+hi)/2
        if mid**n<=value:
            lo=mid
        else:
            hi=mid
    assert lo**n<=value<=hi**n
    return lo,hi


def geometric():
    hits=0
    ratios=set(Q(m,n) for m in range(1,17) for n in range(1,10))
    for rho in sorted(ratios):
        assert entropy_power(rho)>=(1+2*rho)**rho.denominator
        assert 4+2*ceil(rho)<=8*(2+2*rho)
        for p in range(2,25):
            # Last inequality of the proof, and geometric majorization after
            # cancellation of the common factor R^j exp(rho*w).
            assert c(p)*(2+p+p*p*rho)<=8*2**p*(1+p*rho)<=8*(2+2*rho)**p
            for j in range(1,p):
                tau=Q(j,p-1)
                assert (rho/(1+rho))**j<=(1-tau/(1+rho))**(p-1)
                hits+=1
    print("distinct ratios",len(ratios),"geometric comparisons",hits)


def full_sum():
    # Integral parent ratios make eta exact. Bound the *actual* child sums
    # from above and the analytic right hand side from below.
    hits=steps=0
    for rho in map(Q,(1,2,3,4)):
        F=entropy_power(rho)
        R=1+F
        eta=R/F
        for p in range(2,13):
            plan=list(choices(p,rho,Q(1),eta))
            roots=[]
            for h,(v,t) in enumerate(reversed(plan)):
                child=v/(1-t)
                assert child<=rho+eta*(rho-h)/(p-1)
                # R is increasing. Round the input up first to keep
                # exact powers small even at very long denominators.
                rounded=Q(ceil(512*child),512)
                assert child<=rounded
                lo,hi=bounds(rounded)
                roots.append(1+hi)
                steps+=1
            total=Q(2*c(p)+len(plan)*p*c(p))
            for j in range(1,p):
                upper=sum(x**j for x in roots)
                assert upper<=R**j*Q(p-1,j)*F
                total+=8*j*upper
                hits+=1
            assert total<=8*p*R**p
    print("inequality (7) including tangent step",hits,"steps",steps)


def sample():
    # Check the admissible finite policy eta=5/4 separately at smaller p.
    n=0
    for p in range(1,7):
        for rho in sorted(set(Q(i,12) for i in range(1,20))):
            lo,_=bounds(rho)
            assert cost(p,rho)<=8*p*(1+lo)**p
            n+=1
    print("finite policy samples",n)


if __name__=="__main__":
    geometric()
    full_sum()
    sample()
