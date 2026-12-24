"""Exact energy counts and bounds for finite weighted sites in the real estimates."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement,product
from math import prod
assert __debug__


def energy(W,cost):
    # In units of log 2. Exact count below W/2.
    c=[1]+[0]*(W//2)
    for b in cost:
        for j in range(b,len(c)):
            c[j]+=c[j-b]
    J=sum(c)
    small=[x for x in cost if x<=W//4]
    big=[x for x in cost if x>W//4]
    y=prod(Q(2**x,2**x-1) for x in small)
    z=prod(Q(2**x,2**x-1) for x in big)
    assert z<=(1-Q(1,2**(W//4+1)))**(-len(big))
    if J<2**(W//4):
        assert y<=J/(1-Q(J,2**(W//4)))
        return True
    return False


def lattice(d,k):
    if not d:
        yield ()
    else:
        for i in range(k+1):
            for v in lattice(d-1,k-i):
                yield (i,)+v


def finite(xs,z,F,eps):
    def wt(u):
        return z*prod(x**v for x,v in zip(xs,u))
    moments=[0]*len(xs)
    K=0
    for u in lattice(len(xs),F):
        w=wt(u)
        for i,v in enumerate(u):
            moments[i]+=v*w/(1-eps*w)
        K+=w
    L=sum(wt(u) for u in lattice(len(xs),F-1))
    for x,moment in zip(xs,moments):
        if x*z<1:
            assert moment<=x*L/((1-x)*(1-x*z))
    if z<=1:
        for x,moment in zip(xs,moments):
            full=z*prod(1/(1-y) for y in xs)
            assert moment<=2*full*x/(1-x)
            assert K<=full
    return len(xs)


if __name__=="__main__":
    count=0
    for W,d in product((24,48,96),(1,2,4,6,10)):
        for cost in combinations_with_replacement((1,3,5,9,12,17,32),d):
            count+=energy(W,cost)
    assert count>3000
    print("convergent small-axis bounds",count)
    test=0
    for xs,z,F in product(((Q(3,4),Q(1,2)),(Q(5,6),Q(1,4),Q(1,16)),
                          (Q(3,5),Q(1,5),Q(1,5),Q(1,32),Q(1,64))),
                         (Q(1,11),Q(8,9),Q(1),Q(3),Q(14)),(1,3,7)):
        for eps in ((-1,1) if z<1 else (-1,)):
            test+=finite(xs,z,F,eps)
    print("scalar moments evaluated",test)
