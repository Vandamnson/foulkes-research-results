"""Exact thinning, finite projection and an independently checkable fractional filling."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod,comb
assert __debug__


def sums(w):
    d=len(next(iter(w)))
    return (sum(w.values()),)+tuple(sum(v[i]*x for v,x in w.items()) for i in range(d))


def check(d,box,L):
    w={u:Q(min(L+1-sum(u),2),2) for u in product(range(box),repeat=d) if sum(u)<=L}
    mass,*budgets=sums(w)
    assert max(w.values())<=1
    s=1+Q(1,2*d+2)
    p=1-s**(-d-1)
    assert 0<p<=Q(1,2)
    law=defaultdict(Q)
    for u,x in w.items():
        for v in product(*(range(i+1) for i in u)):
            law[v]+=x*prod(comb(i,j)*s**(-j)*(1-1/s)**(i-j) for i,j in zip(u,v))
    assert max(law.values())<=s**d
    assert sum(x*x for x in law.values())<=s**d*sum(x*x for x in w.values())
    result={v+(j,):x*s*prob for v,x in law.items()
            for j,prob in enumerate((1-p,p))}
    assert max(result.values())<=1
    assert sums(result)==(s*mass,*budgets,p*s*mass)
    # Project onto all but the first axis. The cheapest refill has at
    # most the original first moment and preserves every later moment.
    proj=defaultdict(Q)
    for v,x in result.items():
        proj[v[1:]]+=x
    refill={}
    for v,x in proj.items():
        n=int(x)
        for i in range(n):
            refill[(i,)+v]=Q(1)
        refill[(n,)+v]=x-n
    H,*charges=sums(refill)
    assert H==s*mass and charges[0]<=budgets[0]
    assert charges[1:]==budgets[1:]+[p*s*mass]
    u=sum(x*x for x in proj.values())
    assert u-H<=2*charges[0]<=u
    return len(w),len(result)


if __name__=="__main__":
    for d in range(1,7):
        cases=[check(d,b,L) for b,L in ((3,3),(5,4),(2,6),(3,6))]
        print("d",d,"input and output support sizes",cases)
    # Squared sum for independent geometric coordinates, including
    # the exact infinite tails by a geometric series.
    for d in (1,3,12,64,256):
        means=[Q(i%7+1,2+i%13) for i in range(d)]
        ratios=[x/(1+x) for x in means]
        assert prod((1-r)**2/(1-r*r) for r in ratios)==prod(1/(1+2*x) for x in means)
    print("geometric identities through dimension 256")
