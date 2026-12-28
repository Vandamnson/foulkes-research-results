"""Uniform bounds for scaled integrals of absolute Gaussian characters."""
from fractions import Fraction as F
from math import comb, factorial, prod
from functools import cache

PI = F(22, 7)
R = F(50, 157)
BASE = 258

def log_upper(N):
    # A rational upper bound for log N.
    return (N.bit_length()) * F(7,10)

@cache
def moments(N):
    # Bound N^(3-h) times the integral of csc^(h-2) from pi/N to pi/2.
    out = [0, 0, PI*N/2, log_upper(N)]
    for h in range(4, 97):
        out.append((R**(h-3) + (h-4)*out[h-2]/(N*N))/(h-3))
    return out

@cache
def cycle_counts(k):
    # Unsigned permutations with no fixed point, indexed by number of cycles.
    if k < 2:
        return (1,) if k == 0 else (0,)
    a, b = cycle_counts(k-1), cycle_counts(k-2)
    return tuple((k-1)*((a[j] if j<len(a) else 0)
                        + (b[j-1] if j else 0)) for j in range(k//2+1))

@cache
def tail(n, N=BASE):
    assert 5 <= n <= 96 and N >= 2*n
    log = log_upper(N)
    der = moments(N)
    def factor(h, k, m):
        if h >= 3:
            r = h//2
            return der[h]*F(comb(2*r, r), 4**r)
        if k == 5 and m == 2 and h == 0:
            return PI*N*(1+log)
        p = (1+log if m == 1 else 1)
        return PI*F(N**(2-h), 2)*p
    total = 0
    for h in range(n+1):
        k = n-h
        for m, count in enumerate(cycle_counts(k)):
            if count:
                total += comb(n,h)*count*factor(h,k,m)/N**(k-m)
    return total*F(N**n, prod(range(N-n+1,N+1)))

@cache
def point(n, N=BASE):
    # Mean vector <= 1/4. No use of the signs of permutations.
    total = sum(F(comb(n,k),4**(n-k))*sum(F(count,N**(k-m))
                    for m,count in enumerate(cycle_counts(k))) for k in range(n+1))
    return total*F(N**n, prod(range(N-n+1, N+1)))


def verify():
    for k in range(97):
        assert sum(comb(k,j)*sum(cycle_counts(j)) for j in range(k+1)) == factorial(k)
    for n in range(5, 96):
        bound = tail(n)
        assert n**3 * bound**2 < 9
        if n >= 9:
            assert n**3 * bound**2 < F(1,30)**2
    print("Gaussian tails times n^(3/2) below 3 for 5..95 and 1/30 for 9..95")

    n = 96
    assert 30*n*6*(16*n)**3*n**2*F(13,20)**n < 1
    assert 30*n*32*(16*n)**3*n**2*F(28,45)**n < 1
    assert F(13,20)*F(97,96)**6 < 1
    print("From 96 on the bound is 1/(30n) by both large-width estimates")

    for j in range(1, 32):
        total = ((260-j)*point(j)+j*point(j-1))/(260-2*j)
        assert total**2 * F(j+5,5)**3 < 1
    j = 32
    ep = 6*(j+1)*F(13,20)**(j-1)
    assert j*ep**2*F(j+5,5)**3 < 1 and F(13,20)*F(33,32)**3 < 1
    print("Adjacent differences pass the pointwise outer bound")

    for j in range(8,97):
        large = F(0)
        for t, w in ((j,260-j),(j-1,j)):
            large += w*(F(260,259)**3*tail(t)+F(32,259)*point(t))
        large /= 260-2*j
        assert j**3*large**2 < F(3,20)**2,(j,float(j**3*large**2))
    j = 97
    assert (F(260,259)**3 * F(j+1,30*(j-1))*F(j,j-1)**2
           + F(32,259)*6*j**2*(j+1)*F(13,20)**(j-1)) < F(3,20)
    print("Adjacent tails times j^(3/2) below 3/20 for every j >= 8")


if __name__ == "__main__":
    verify()
