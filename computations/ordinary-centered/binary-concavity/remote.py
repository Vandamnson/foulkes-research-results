"""Rational estimates at the endpoints for the intermediate widths."""
from fractions import Fraction as F
from math import comb, prod


def moments(N, h):
    # Upper bounds for the integral with variable v=u/pi, before pi^3.
    if h <= 2:
        return F(N**(3-h), 8*(3-h))
    if h == 3:
        return F(N, 32)
    return (F(7, 3) + F(8, h-3)) / 4**h


def estimate(n, N):
    der = [F(1), F(0)]
    for k in range(2, n+1):
        der.append(F(k-1, N) * (der[-1] + der[-2]))
    factor = F(N**n, prod(range(N-n+1, N+1)))
    return 32 * factor * sum(comb(n, h) * der[n-h] * moments(N, h)
                             for h in range(n+1))


def direct(n, N):
    return 6 * N**3 * F(13, 20)**n * (2*n*n) < 1


def threshold(n):
    N = 2*n
    while 4*n**3 * estimate(n, N)**2 >= 1:
        N += max(2, N//8)
    if direct(n, N):
        return 2*n
    return N


if __name__ == "__main__":
    n = 96
    assert 12 * 64**3 * n**5 * F(13,20)**n < 1
    assert 64 * 64**3 * n**5 * F(32,63)**n < 1
    assert F(13,20) * F(n+1, n)**5 < 1
    print("Large-width endpoint and geometric decay verified.")
    for n in range(9, 96):
        T = threshold(n)
        print(f"n={n}, first N covered={T}, p to check={T-n-1 if T>2*n else 0}")
