"""Rational bounds used in the short-output estimates."""
from fractions import Fraction as F
from math import comb, factorial


def principal(n):
    b=F(9,2)
    return sum(comb(n+1,i)*F(-1,6*n)**i*
               (b**(3+2*i)/(3+2*i)-F(3,8*n)*b**(5+2*i)/(5+2*i))
               for i in range(n+2))


def negative(n,c):
    w=4*c*n/6
    upper=(4/w+4/w**2+2/w**3)/sum(w**i/factorial(i) for i in range(17))
    return n**3*upper**2


if __name__=="__main__":
    for n,lower in ((8,F(317,100)),(64,F(552,100))):
        assert principal(n)>lower
        assert lower-F(1,5)-F(3,20)>(F(14,5) if n==8 else F(51,10))
        print("principal lower bound from",n,lower)
    for n,c in ((8,F(9,10)),(25,F(49,100))):
        assert negative(n,c)<F(1,5)**2
    upper=F(22,7)/16*(6/F(49,100))**3
    assert upper<F(19)**2
    assert (19+F(3,20))*F(260,259)**3<20
    assert F(2,259)*20*F(9,8)**2 < F(14,5)
    assert F(20,9)*(1+F(63*62,259*134))<F(14,5)
    assert 20*(F(1,65)+F(1,8))<F(51,10)
    assert 20*F(131,2*259)<F(51,10)
    print("tail, common upper bound and dimension estimates verified")
