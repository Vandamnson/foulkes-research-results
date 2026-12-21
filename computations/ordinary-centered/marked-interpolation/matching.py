"""Check the matching generators, degree caps and the partition lower bounds."""
from functools import cache
from fractions import Fraction as Q
from math import comb, prod

assert __debug__


@cache
def match(x, j):
    # Recursively leave the first point unmatched, or select its partner.
    if j == 0:
        return 1
    if len(x) < 2*j:
        return 0
    return match(x[1:], j)+sum((x[0]-y)**2*match(x[1:i]+x[i+1:], j-1)
                               for i, y in enumerate(x[1:], 1))


def check():
    grids = linear = 0
    for a in range(2, 17):
        for j in range(1, a//2+1):
            val = []
            for s in range(a+1):
                x = (1,)*s+(0,)*(a-s)
                v = match(x, j)
                assert v == comb(s, j)*prod(a-s-t for t in range(j))
                val.append(v)
                grids += 1
            # Derivative at zero in the Newton forward-difference basis.
            coef = Q(0)
            for k in range(1, a+1):
                val = [y-x for x, y in zip(val, val[1:])]
                coef += Q((-1)**(k-1)*val[0], k)
            assert coef == Q((-1)**(j-1)*prod(a-t for t in range(j)), j)
            linear += 1
    print("evaluations and linear coefficients", grids, linear)


def partitions(K, start=1, end=None):
    p = [1]+[0]*K
    for i in range(start, (end or K)+1):
        for k in range(i, K+1):
            p[k] += p[k-i]
    return p


def family():
    tests = 0
    print("m a g first second third remaining-ones S-lower gap-lower")
    for m in range(16, 101):
        a = comb(m+2, 2)
        B = comb(m+2, 3)
        K, r = (a+1)//2, m//2
        H = 2*K
        N = 2*B+H
        for g in range(1, m//4+1):
            D = a-1
            L = D-g*m
            assert L >= m+3 and N+B+H <= a*L
            assert N < (m+1)*(D+1)-g*comb(m+1, 2)
            assert m+K <= D-g and 1+m+H > a+g
            assert comb(r, 2) <= K
            first = a*(a+g)-(a-1)-N
            assert first >= B+H+1
            tests += 1
        if m not in (16, 24, 32, 64, 100):
            continue
        p = partitions(K)
        limited = partitions(K, 2, a//2)
        source = p[K]-p[K-1]-a % 2
        gap = p[K-1]-p[K-r-1]
        assert limited[K] == source > 0
        assert sum(limited[K-i] for i in range(1, r+1)) == gap >= 2**(r-2)
        print(m, a, g, first, B+H+1, B+1, a-3, source, gap)
    print("parameter pairs", tests)


if __name__ == "__main__":
    check()
    family()
