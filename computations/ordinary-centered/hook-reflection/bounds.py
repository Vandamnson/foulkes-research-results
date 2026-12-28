"""Rational certificates for the estimates at N >= 270."""
from fractions import Fraction as F
from math import factorial, comb, prod
from functools import cache
import sys
sys.path.insert(0, "../long-strings")
from tails import cycle_counts, moments, log_upper

N0 = 270
PI = F(22, 7)
lo = F(157, 50)


def exponential_lower(x, m=14):
    return sum(x**i / factorial(i) for i in range(m+1))


def main_arc():
    assert F(8*(N0-8), N0) > F(15, 2)
    assert 5*lo**2/4 > 12 and F(16*2, 15) < lo**2/4
    # Integrate the degree-15 lower Taylor polynomial for exp(-5*w^2/24).
    lower = F(0)
    for k in range(16):
        for j, c in enumerate((1, -2, 1)):
            a = 3+2*k+2*j
            lower += (-F(5,24))**k / factorial(k) * c*F(4**a, 45**j * a)
    assert lower > F(13,4)
    assert PI*6**3*F(15,13)**3 / 12**2 < F(27,10)**2
    print("principal arc above 13/4 minus 27/10")


def tails_large():
    # B. The first branch uses the >= 9 estimate, the second v <= 9.
    assert F(2**3, 90**2) < F(1,10)**2
    assert (F(9, 3*262)*3)**2 * 2**3 < F(1,10)**2
    # Positive term when min(t,A) >= 9 and A <= 260.
    assert F(15,2)**3 / 120**2 < F(1,4)**2
    # Small t, u >= 9. The interval pi/N to pi/W, then the outer tail.
    r = F(30,29)
    c = F(37,50)
    assert F(49,100)*lo**2/(6*r**2) > c
    assert 17**3 * 16 < exponential_lower(8*c)**2 and F(3,34) < c
    short = (PI*r)**2 * PI*(r-1) / 16
    assert short < F(2,25)
    assert (F(3,80)*r**3)**2 * F(17,8)**3 < F(3,20)**2
    assert F(2,25) + F(3,20) < F(1,4)
    print("outer bounds below 1/10 for B and 1/4 for the first term (large indices)")


@cache
def mixed(t, j):
    # Absolute integral for [N]/N * F_(t,N) * F_(j,L).
    N = N0
    L = N-t-2
    def prefactor(n):
        return F(L**n, prod(range(L-n+1,L+1)))
    total = F(0)
    for f in range(t+1):
        for g in range(j+1):
            for m, count1 in enumerate(cycle_counts(t-f)):
                for n, count2 in enumerate(cycle_counts(j-g)):
                    if not count1*count2:
                        continue
                    h, k = f+g+1, t-f+j-g
                    if h >= 3:
                        weight = moments(N)[h]
                    else:
                        assert m+n >= 1 and k-m-n >= 3-h
                        factor = 1+log_upper(N) if m+n == 1 else 1
                        weight = PI*N**(2-h)*F(N,L)*factor/2
                    total += (comb(t,f)*comb(j,g)*count1*count2
                              *weight*F(N,L)**g/L**(k-m-n))
    return prefactor(t)*prefactor(j)*total


def tails_small():
    count = 0
    for t in range(4,9):
        W = N0-t-1
        for u in range(4,9):
            for j in (u-1,u):
                q = ((W-j)*mixed(t,j)+j*mixed(t,j-1))/(W-2*j)
                assert q**2*(t+u)**3 < F(1,25)**2
                count += 1
    print("mixed tails below 1/25 for", count, "choices of t,u,j")
    margin = F(13,4)-F(27,10)-F(1,10)-F(1,4)
    assert margin == F(1,5)
    print("combined scaled integral above", margin)


if __name__ == "__main__":
    main_arc()
    tails_large()
    tails_small()
