"""Exact endpoint checks for Proof.md. Logarithm is bounded symbolically."""
from fractions import Fraction as F
from math import factorial


def main():
    c = F(694, 1000)
    # The positive exponential series proves ln 2 < c.
    assert sum(c**i/factorial(i) for i in range(7)) > 2
    a = 2**37
    L = F(192, 10**12)
    s = F(1, 2**36)
    t = F(53, 10**12)
    assert 38*c/a < L and s*L < t*t
    R = F('1.001')
    assert 1/(1+s) > F('.999')
    assert F(27, 28) < (1-4*s-F(18, a))**2
    assert F('.999')/90000 > 1001*L
    assert F('.999')*F('.9')*32000/28 > 1001
    assert 16*(2+s) < 33 < 6**2
    assert 33*R < 34 and 6*R < F('6.01')
    U = F(62, 10**7)
    assert max(32000*L, s+34*L+F('6.01')*t) < U < F(1, 1000)-F(1, a)
    assert 1-U-s > F('.999')
    assert 1-U-s-F(1, 3) > R/2
    assert 1000*F(a+1, a) < 1001
    assert 1001*R < 1003
    V = F(194, 10**9)
    assert 1003*L+F('6.01')*t < V
    for factor, divisor in ((48000, 48500), (1200, 1201)):
        cost = factor*(F(1, divisor)+s+V)
        assert cost < 1
        print('mixed coefficient', factor, 'upper bound', cost)
    assert 1000*R/F('.999')*F(a+1, a) < 1003
    assert (1+U+F(2, a))/(1-U-F(2, a)) < F('1.00002')
    assert F('1.00002')*F(a+1, a)*1000 < 1001
    print('All normalized endpoint inequalities hold.')


if __name__ == '__main__':
    main()
