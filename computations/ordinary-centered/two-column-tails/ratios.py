"""Exact checks of the three consecutive ratios and the decreasing first ratio."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import prod
from rows import start, pieces

assert __debug__


def check(q, profiles):
    @cache
    def z(i):
        assert i >= 1
        return Q(i) if q == 1 else (1-q**i)/(1-q)

    @cache
    def fact(i):
        assert i >= 0
        return z(i)*fact(i-1) if i else Q(1)

    @cache
    def g(a, b):
        return fact(a+b)/(fact(a)*fact(b))

    tally = Counter()
    for a, b, m, n in profiles:
        alpha, x, d = m-n+1, a-m-1, b-a
        mass = {}
        for (k, j, h), C, rs, num, den in pieces(a, b, m, n):
            if k == 1:
                continue
            D = sum(i*v for i, v in rs)+sum(num)-sum(den)
            K, rem = divmod(a*b-m-n+C-D, 2)
            assert rem == 0
            l = n-k
            assert K-start(a, m, n) == j+h*(alpha+1+h)+l*(alpha+1+h+l)
            mass[l, j, h] = (q**(K-start(a, m, n))*prod(g(*r) for r in rs)
                             *prod(z(i) for i in num)/prod(z(i) for i in den))
        tally["profiles"] += 1
        for (l, j, h), w in mass.items():
            k, c, r = n-l, x+j, b-j
            u, v = c-h, x+d+k-j-1-h
            H, D = alpha+1+h, d+k-1-2*j
            tally["terms"] += 1
            if (l+1, j, h) in mass:
                R = (q**(H+2*l+1)*z(D-1)/z(D)*z(k)/z(k-2)
                     *z(r-1-l)/z(r-1-l+u)*z(v)*z(k-2-h)
                     *z(alpha+c+l+1)/(z(l+1)*z(alpha+l+1)*z(H+l+1)))
                assert w*R == mass[l+1, j, h]
                tally["l"] += 1
                if l:
                    assert R < w/mass[l-1, j, h]
                    tally["decrease"] += 1
            if (l, j+1, h) in mass:
                R = (q*z(D-2)/z(D)*z(alpha+c+l+1)/z(alpha+c+1)
                     *z(r-1-l)/z(r-1)*z(v)/z(u+1))
                assert w*R == mass[l, j+1, h]
                tally["j"] += 1
            if (l, j, h+1) in mass:
                R = (q**(alpha+2+2*h+l)*z(u)*z(v)*z(k-2-h)/
                     (z(h+1)*z(H+l+1)*z(r-1-l+u)))
                assert w*R == mass[l, j, h+1]
                tally["h"] += 1
    print(q, *(tally[k] for k in ("profiles", "terms", "l", "j", "h", "decrease")), flush=True)


if __name__ == "__main__":
    print("q profiles terms l j h decrease")
    data = [(a, a+d, m, n) for a in range(4, 13) for d in range(1, 7)
            for m in range(2, a-1) for n in range(2, m+1)]
    for q in [Q(1), Q(2, 3), Q(9, 10)]:
        check(q, data)
    for q in [Q(1), Q(1, 2)]:
        check(q, [(24, 27, 19, 17), (64, 72, 55, 46), (100, 103, 86, 83)])
