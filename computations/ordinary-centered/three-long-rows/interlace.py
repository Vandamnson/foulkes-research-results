"""Determinant identity, inverse moments and conditional comparison, both ends."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random


def delta(z):
    return prod(a-b for a, b in combinations(z, 2))


def rise(x, n):
    return prod(range(x, x+n))


def box(a):
    return product(*(range(y, x) for x, y in zip(a, a[1:])))


def reference(X, M):
    return F(delta(X)*prod(rise(x, M+1) for x in X), rise(M+1, len(X)))


def test_sum(X, M):
    values = [(z, delta(z)*prod(rise(v+1, M) for v in z))
              for z in box(X+(0,))]
    total = sum(f for _, f in values)
    assert reference(X, M) == total
    for g in range(1, M+1):
        upper = F(rise(M+1, len(X)), rise(M-g+1, len(X)))
        assert (reference(X, M-g)/total
                *prod(rise(x+M-g+1, g) for x in X)) == upper
        for B in (M, M+7):
            top = prod(x+B for x in X)
            val = sum(f*F(top, prod(y+B for y in z))**g for z, f in values)
            assert val <= upper*total
    return 2*M


def check_prefix(a, b, q, h, c):
    j = len(a)
    M = j-1-2*q
    X = tuple(t-c for t in a[:h])
    assert X[-1] > 0
    mass, weighted, ratios = 0, 0, {}
    g = 1+M//2
    for z in box(X+(0,)):
        actual = tuple(t+c for t in z)+b[h:]
        f = delta(actual) if actual[h-1] >= a[h] else 0
        ratios[z] = F(f, delta(z)*prod(rise(t+1, M) for t in z))
        for i in range(h):
            prev = z[:i]+(z[i]-1,)+z[i+1:]
            if prev in ratios:
                assert ratios[prev] <= ratios[z]
        mass += f
        weighted += f*F(prod(t+j for t in X), prod(t+j for t in z))**g
    assert mass > 0
    assert weighted <= mass*F(rise(M+1, h), rise(M-g+1, h))
    return len(ratios)


if __name__ == "__main__":
    exact = moments = 0
    for h in range(1, 5):
        for z in combinations(range(1, 10), h):
            for M in range(7):
                moments += test_sum(z[::-1], M)
                exact += 1
    rng = Random(30012)
    prefixes = tested = nonintegral = 0
    for j in range(4, 15):
        for _ in range(55):
            q = rng.randint(1, min(3, (j-2)//2))
            a = tuple(sorted(rng.sample(range(2*j+5), j), reverse=True))
            b = tuple(rng.randrange(y, x) for x, y in zip(a, a[1:]))
            middle = b[q:-q]
            c = sum(middle)//len(middle)
            nonintegral += sum(middle) % len(middle) != 0
            aa = tuple(1-x for x in a[::-1])
            bb = tuple(-x for x in b[::-1])
            assert all(x > y >= z for x, y, z in zip(aa, bb, aa[1:]))
            for h in range(1, q+1):
                tested += check_prefix(a, b, q, h, c)
                tested += check_prefix(aa, bb, q, h, -c)
                prefixes += 2
    print("Interlacing sums and inverse moments:", exact, moments)
    print("Conditional prefix laws and reference points:", prefixes, tested)
    print("Parent and child samples with nonintegral middle mean:", nonintegral)
