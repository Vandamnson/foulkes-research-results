"""Finite checks of the circle argument and batch capacities in Stages.md."""
from itertools import product
from fractions import Fraction
from random import Random


def rotations():
    count=0
    for n in range(1,8):
        for values in product(range(4), repeat=n):
            total=sum(values)
            if not total:
                continue
            for numer, denom in [(101,100),(11,10),(2,1)]:
                # Values are point masses at 1/n,2/n,...,1.
                # In a gap before the next point, the minimal waiting
                # time for mass bounds is the maximum over all prefixes.
                measure=0
                for k in range(n):
                    acc=0
                    need=0
                    for j in range(n):
                        acc+=values[(j+k)%n]
                        need=max(need,n*denom*acc-numer*j*total)
                    measure+=max(0,numer*total-need)
                assert measure >= (numer-denom)*n*total
                count+=1
    print("Simultaneous prefix rotation inequalities",count)


def many():
    rng=Random(397133)
    count=0
    for E in range(1000,10000,500):
        T=E//100
        d=E//3
        t=d-2*T
        eps=Fraction(1,5)
        # Allow enough final reserve by limiting stages in finite examples.
        for J in range(1, min(T//8,100)):
            levels=sorted((1-eps)/(1+eps)**k for k in range(J))
            z=0
            for f in range(d-T-T//10,d-T+1):
                if eps*(f-t)<J:
                    continue
                reserved=0
                z=0
                for y in levels:
                    b=(y-z)*f
                    u=(y-z)*t
                    r= -(-b.numerator // b.denominator)
                    assert r>=-(-u.numerator//u.denominator)
                    reserved+=r
                    z=y
                assert f-reserved>=-(-(eps*t).numerator//(eps*t).denominator)
                count+=1
    print("Near-full middle intervals and final batch capacity",count)


if __name__=="__main__":
    rotations()
    many()
