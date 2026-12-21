"""Central variance in two growing families, with exact rational sums."""
from functools import cache
from fractions import Fraction as Q
from math import comb, lcm, prod
from rows import pieces, start
from moments import series

assert __debug__


@cache
def g(i, j):
    return comb(i+j, j)


def variance(data):
    a, b, m, n = data
    scale = lcm(*range(1, a+1))
    W = shift = inside = between = 0
    for (_, _, _), C, rs, num, den in pieces(*data):
        # For k >= 2 the two denominator lengths k, k-1 are coprime.
        mult, rem = divmod(scale, prod(den))
        assert not rem
        mass = mult*prod(num)*prod(g(i, j) for i, j in rs)
        v12 = (sum(i*j*(i+j+1) for i, j in rs)
               +sum(j*j-1 for j in num)-sum(j*j-1 for j in den))
        W += mass
        shift += mass*C
        inside += mass*v12
        between += mass*3*C*C
    assert not shift and not W % scale
    V = Q(inside+between, 12*W)
    if a <= 25:
        f, _ = series(data)
        assert sum(f)*scale == W
        D = a*b-m-n-2*start(a, m, n)
        assert V == Q(sum(z*(2*i-D)**2 for i, z in enumerate(f)), 4*sum(f))
    return V, Q(between, 12*W)


def trunc(x):
    val = x*10**7
    v = val.numerator//val.denominator
    return f"{v//10**7}.{v%10**7:07d}"


if __name__ == "__main__":
    print("a b m n    V0/(a^2 n / 6)    variance of means / (a^2 n^2 / (4(a+n)))")
    for t in (4, 5, 8, 12, 16, 20, 24):
        a = t*t
        b = a+t
        m = a-t-2
        for n in (3*m//4, m):
            beta = Q(n, a)
            V, between = variance((a, b, m, n))
            total = (2*beta+beta**2-beta**3)/(12*(1+beta)**2)
            extra = beta**2/(4*(1+beta))
            assert total+extra == beta/6
            print(a, b, m, n, trunc(V/(a**3*(total+extra))),
                  trunc(between/(a**3*extra)), flush=True)
        g.cache_clear()
