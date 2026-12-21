"""Rational checks for thresholds and the estimates used in the manuscript."""
from fractions import Fraction as F
from math import factorial
assert __debug__


def bounds():
    # 2/3 < log(2) < .694, 2.7 < e < 3.
    assert sum(F(694,1000)**i/factorial(i) for i in range(6)) > 2
    assert sum(F(1,factorial(i)) for i in range(6))>F(27,10)
    # H >= 10^5 y, y >= 10, q >= g/1100.
    assert F(10**6,32)-2 >= F(10**6,33)
    assert F(10**6,33)*(F(1,1000)-F(1,1100))>1
    assert F(10**5,33*1100)>2
    assert 4*2*100 <= 1000 and F(1100,2)==550
    assert 4*550*2*F(41,32) <= 6000
    assert F(6,45-F(1,2)) < F(14,100)
    assert 36/(1-F(3,32)) < 40
    assert F(103,100)*4*17*2*F(694,1000)*2 < 195
    assert F(74,100)*F(41,64) < F(48,100)
    assert F(52,100)-F(101,100*64) > F(1,2)
    assert F(14,100) - F(22,100)*F(2,3) < -F(1,200)
    assert F(76,100)-F(22,100) > F(101,200)
    # Bounds on test count, group size, final costs, and complete columns.
    assert 1001*17*(101+6000) < F(27,10)**20
    assert F(27,10)**20 > max(24,16,4*(2+3),2*(80+12))
    assert F(27,10)**(2*142-280) > 13
    assert F(27,10)**280 * F(2,3)**2 > 3**10
    print("sampling, scheduling, balancing, both dimension losses and complete columns passed")


def examples():
    # y=log(b) is between (2/3)n and .694 n for b=2^n.
    # Use a moderately large integer n to test explicit thresholds rather
    # than constructing shapes with b entries. These are additional examples.
    n=4096
    b=2**n
    C=3**280
    y=n
    a=b//2
    m=8*C*y*y
    N=b+(m-1)*(b//2)
    assert m<=a and (b-a)*N>=C*b*b*y*y
    assert a*b-(m-1)*(b//2)>=b
    print("area example: b=2^4096, a=b/2, m=8*3^280*4096^2, W=0")
    # Use bounds on e computed by its power series for an example
    # satisfying the tall test but missing the area test with the same C.
    lo=sum(F(1,factorial(i)) for i in range(17))
    hi=lo+F(2,factorial(17))
    k=int(3*hi**280*n)+1
    a=b-k
    m=3*b//4
    N=b+(m-1)*(b//2)
    assert m<a and a*b-(m-1)*(b//2)>=b
    assert k*(b//2)>=hi**280*b*n
    assert k*N<lo**280*b*b*(F(2,3)*n)**2
    print("tall example: b=2^4096, m=3b/4, W=b/2, k =",k)
    print("tall sufficient and area insufficient at C=exp(280)")


if __name__=="__main__":
    bounds()
    examples()
