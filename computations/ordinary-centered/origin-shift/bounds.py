"""Compare the rational area test and the iterated integer test."""
from fractions import Fraction as Q
from math import comb

assert __debug__


def adjusted(k):
    a = (3**k-1)//2
    assert (a-k) % 2 == 0
    return a, (a-k)//2


def closed(n, g, k):
    a, h = adjusted(k)
    c = n+g-1
    return Q(k*c-(g-1)*a+n-1-k)/(1+Q(h, n-1))


def possible(n, g, u):
    c = n+g-1
    t, total = n, 0
    for k in range(1, n):
        if t == 1:
            return u >= total+n-k
        total += t
        if u < total+n-1-k:
            return False
        if k == n-1:
            return True
        m = (u-total)//(n-1-k)
        t = max(1, 3*t-2*c-m)
    return True


def bound(n, g):
    cutoff = min(n-1, 2*n.bit_length()+5)
    best, k = max((closed(n, g, k), k) for k in range(1, cutoff+1))
    # Report the strongest of the tested k, with no claim of optimality.
    lo, hi = 0, (n-1)*(n+g-1)
    while lo+1 < hi:
        mid = (lo+hi)//2
        if possible(n, g, mid):
            hi = mid
        else:
            lo = mid
    assert hi >= best and possible(n, g, hi) and not possible(n, g, lo)
    print("a", n, "g", g, "k", k, "rational U <=", (best.numerator-1)//best.denominator,
          "iterated U <=", lo)


def examples(t):
    r0 = 6*t
    n = comb(r0, 2)//3
    u = n-1+comb(r0, 2)
    assert n % 2 == 1 and u == 4*n-1 and u//(n-1) == 4
    for g in (1, n//80):
        c = min(n+g-1, comb(r0+1, 2))
        hit = []
        for k in range(1, 5):
            a, h = adjusted(k)
            demand = k*c-(c-n)*a-4*h
            actual = comb(r0+1, 2)+k-1
            hit.append(actual < demand or u < demand+n-1-k)
        assert hit == [False]*3+[True]
        print("capped wedge", n, g, u, "first useful k", hit.index(True)+1)


if __name__ == "__main__":
    for n in range(3, 19):
        for g in range(1, n+3):
            flags = [possible(n, g, u) for u in range((n+g-1)*(n-1)+1)]
            assert flags == sorted(flags)
            assert flags.index(True) >= max(closed(n, g, i) for i in range(1, n))
    print("small bounds agree")
    for n in (20, 100, 1000, 10**5, 10**8):
        for g in (1, 5, 15):
            bound(n, g)
    for t in (7, 11, 21):
        examples(t)
