"""Second-row center versus exact finite first-axis budgets, equal and unequal later means."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from packing import primal
from transition import exact
assert __debug__


def unequal(cost,z):
    # Build a first-moment constraint from a rational affine cutoff.
    # For any competitor P, dot(P,h)>=dot(h,h)/sum(h), giving
    # the matching dual bound by Cauchy-Schwarz, h=(z-cost.v)_+.
    h={v:z-sum(x*y for x,y in zip(v,cost))
       for v in product(*(range((z-1)//b+1) for b in cost))}
    h={v:y for v,y in h.items() if y>0}
    H=sum(h.values())
    budgets=tuple(sum(y*v[j] for v,y in h.items()) for j in range(len(cost)))
    n=sum(y*y for y in h.values())
    assert z*H-sum(x*y for x,y in zip(budgets,cost))==n
    B=sum(comb(y,2) for y in h.values())
    center=Q(n,2)
    assert B==center-Q(H,2)
    assert z*H-B-sum(x*y for x,y in zip(cost,budgets))==sum(
        sum(y-i for i in range(y)) for y in h.values())
    print("later prices",cost,"H",H,"exact first moment",B,"center",center)


if __name__=="__main__":
    counts=lower=0
    for H in range(3,14):
        for m in range(1,H-1):
            for q in range(2,10):
                B=primal(H,m,q)
                center=H**2/(2*exact(m,Q(q-1,H)))
                assert center-Q(H,2)<=B<=center
                lower+=int(B==center-Q(H,2))
                counts+=1
    print("integral masses and exact LP optima",counts,"sharp lower bounds",lower)
    for costs,z in (((1,2),9),((3,5,7),19),((2,2,3,5),13),((4,6,7,9,9),25)):
        unequal(costs,z)
    print("checked concentration factors for successive masses")
    for m in (1,2,5,11,27,48):
        for theta in (Q(1,5),Q(1,2),Q(1),Q(9,4)):
            for p in (Q(1,5),Q(1,1000)):
                ratio=p**2*exact(m,theta)/exact(m,theta/p)
                assert p**(m+2)<=ratio<=p**2
            assert exact(m+1,theta)>=(1+2*theta)*exact(m,theta)
