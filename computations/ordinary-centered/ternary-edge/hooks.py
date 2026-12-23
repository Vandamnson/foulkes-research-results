"""Corner ratios, column differences and fluctuations, using exact arithmetic."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import prod
from finite import parts
assert __debug__


def hooks(shape):
    for i,w in enumerate(shape):
        for j in range(w):
            yield w-j+sum(v>j for v in shape[i+1:])


def costs(shape):
    return sum(r*(r-1)//2 for r in shape)


def corners(shape):
    for i,r in enumerate(shape):
        if i+1==len(shape) or shape[i+1]<r:
            yield shape[:i]+((r-1,) if r>1 else ())+shape[i+1:]


@cache
def P(shape,x):
    return x**costs(shape)/prod(1-x**h for h in hooks(shape))


def principal():
    count = 0
    for n in range(1,15):
        for shape in parts(n):
            H = Counter(hooks(shape))
            assert sum(H.values())==n
            t = max(H.values())
            assert t*(t+1)<=2*n
            for theta in corners(shape):
                for x in (F(1,11),F(2,3),F(30,31)):
                    assert P(theta,x)*(1-x)**2*x**n <= P(shape,x)
                    count += 1
    print('corner ratios',count)


def columns():
    count = 0
    for h in range(18):
        for g in range(1,10):
            for x in (F(1,11),F(2,3),F(99,100)):
                B = 1-prod(1-x**j for j in range(h+1,h+g+1))
                assert x**(h+1)<=B<=1
                full = P((1,)*(h+g),x)
                prev = P((1,)*h,x)
                rhs = sum(x**j*P((1,)*j,x) for j in range(h+1,h+g+1))
                assert full*B==full-prev==rhs>0
                count += 1
    print('column differences',count)


def modulus():
    # Rational points on the unit circle. Hook phase is the h-th power.
    count = 0
    for a,b,c in ((3,4,5),(-5,12,13),(7,-24,25)):
        assert a*a+b*b==c*c
        u,v = F(1),F(0)
        for h in range(1,32):
            u,v = (u*a-v*b)/c,(u*b+v*a)/c
            for x in (F(1,4),F(3,4),F(500,501)):
                y = x**h
                ratio = (1-y)**2/((1-y*u)**2+(y*v)**2)
                assert ratio==1/(1+2*y*(1-u)/(1-y)**2)<=1
                count += 1
    print('hook modulus identities',count)


def variance():
    # Independent enumeration of the geometric weights and two moments.
    for x in (F(1,3),F(2,3),F(9,10)):
        for h in (1,3,5,13):
            y = x**h
            mass = m1 = m2 = F(0)
            term = 1-y
            for j in range(1001):
                mass += term
                m1 += j*h*term
                m2 += (j*h)**2*term
                term *= y
            assert abs(1-mass)<F(1,10**44)
            assert abs(m2-m1*m1-h*h*y/(1-y)**2)<F(1,10**37)
    print('geometric variance bounds',12)


if __name__=='__main__':
    principal()
    columns()
    modulus()
    variance()
