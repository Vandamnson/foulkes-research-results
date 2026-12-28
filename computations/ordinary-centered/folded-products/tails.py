"""Rational estimates using the cycle and principal integrals."""
import sys
from math import comb
from fractions import Fraction as F
sys.path.insert(0,"../long-strings")
from tails import tail
from arcs import negative

# For N >= 110, r = min of the Gaussian indices >=9.
# The cycle bound is decreasing at and above each given N.
for m in range(9,96):
    if m<=46:
        assert m**3*tail(m,110)**2<F(1,9),m
        continue
    start=max(110,2*m)
    stop=start
    while m**3*tail(m,stop)**2>=F(1,9):
        stop+=4
    for N in range(start,stop):
        b=1-F(3*m*(N-m),2*N*N)
        assert (6*N**3*m**2)**2*b**N<F(1,9),(m,N)
print("Gaussian integral bound 1/3 at m=9..95")
for m in range(96,129):
    # if N<258 the earlier independent choices estimate suffices
    assert 6*258**3*m**2*F(13,20)**m<F(1,3)
print("remaining m at N<258 verified")
assert F(28,9)**3<F(11,2)**2
j=20
assert 36*j*(j+1)**2*F(13,20)**(2*j-2)*F(j+9,9)**3<1
assert F(13,20)*F(21,20)**3<1
print("outer multiplier bound 11/2")

# Principal part and possible negative contribution.
r=9
val=sum(comb(r+1,i)*F(-1,6*r)**i*
        (F(3**(3+2*i),3+2*i)-F(3**(5+2*i),2*r*(5+2*i)))
        for i in range(r+2))*F(99,100)
assert val>F(13,5)
print("principal lower bound 13/5")
assert F(110-16,110)>F(85,100)
for m,c in ((9,F(85,100)),(17,F(1,2))):
    assert negative(m,c)<F(1,2)**2,(m,c,float(negative(m,c)))
b=F(157,100)
# (1+w/m)^(3/2) exp(-w*b^2/16) <= 11/10.
# Derivative is nonpositive after 24/b^2-m <1.
assert 24/b**2-9<1
# A simple uniform estimate on the first unit interval.
assert F(1,6)-b**2/16<F(1,50)
assert F(50,49)<F(11,10)
assert F(13,5)-F(11,20)-F(11,6)>0
print("negative part below 11/20 and total positive")
