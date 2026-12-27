"""Rational arithmetic checks of (10)-(16) and the final margin."""
from fractions import Fraction as Q
from math import comb, factorial
from itertools import combinations

assert __debug__


def donor_lists(n, low=2):
    yield ()
    for k in range(low, n+1):
        for other in donor_lists(n-k, k):
            yield (k,)+other


def donor_bound(weights, s):
    out = Q(0)
    for S in combinations(weights, s):
        for j, d in enumerate(S):
            val = Q(2, len(weights)*(d-1))
            for v in S:
                val *= v
            out += val
    return out


def counts(n):
    L = 2*n
    a = 8192*n*n
    x = Q(n*n, a-n)
    assert x <= Q(1, 8191)
    assert a >= 2*n and Q(a-n+2, 2*(a-n+1)) <= Q(11, 20)
    assert (1+Q(1, L))**(2*n) < 3
    assert (1+Q(2, L))**n < 3
    assert (1+Q(1, L))**n < 2
    for k in range(3):
        for z in range(k, n+1):
            ratio = Q(comb(z, k)*factorial(k), comb(z-k+2, 2))
            assert ratio <= (1, 2, 2)[k]

    for e in range(1, n+1):
        assert 1+Q(11, 10)*(e*(e-1)+4*e+2) <= 8*e*e
        assert 2*e*(1+Q(11, 10)*(e-1)) <= 8*e*e
        assert e+Q(1, 2)+2*(e+Q(1, 2))**2 <= 8*e*e
        for s in range(n//2+1):
            for v in range(e+1):
                q = s+v
                if 2+q < e:
                    continue
                umin = max(0, q-e)
                assert 1+v-umin <= 1+e-s
                assert 1+v-max(0, q+1-e) <= e-s
                assert Q(factorial(q+1), factorial(2+q-e)) <= (
                    factorial(e-1)*comb(s+e+1, e-1))
        # Retain the factorial ratio and both binomial sums.
        series = sum(comb(n, s)*Q(factorial(e-1)*comb(s+e+1, e-1), L**s)
                     for s in range(n+1))
        ordinary = (2*8*e**2*comb(n, e)*2**e*L**e*
                    (1+Q(1, L))**n*series/(a-n)**e)
        assert ordinary <= (192*x if e == 1 else 192*e*(8*x)**e)
        pure = Q(8*e*comb(n, e)*2**e*L**e*factorial(e+2), 6*(a-n)**e)
        assert pure <= Q(4, 3)*e*(e+1)*(e+2)*(4*x)**e
        assert ordinary+pure <= (224*x if e == 1 else 1024*e*(8*x)**e)
    cases = 0
    for sizes in donor_lists(n):
        for s in (1, 2):
            if len(sizes) >= s:
                assert donor_bound(sizes, s) <= 4*n**(s-1)//factorial(s-1)
                cases += 1
    print('n', n, 'donor tests', cases)


if __name__ == '__main__':
    for n in (3, 4, 5, 7, 10, 13, 17, 21, 25):
        counts(n)
    x = Q(1, 8191)
    tail = 1024*64*x*(2-8*x)/(1-8*x)**2
    assert tail < 17
    assert 192+32+17+3 == 244
    assert 30*244*x < 1
    print('tail divided by x at endpoint', tail)
    print('recovery times error at most', 30*244*x)
