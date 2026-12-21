"""Rational tests for the asymmetric pair score in (13) and (14)."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random


def shifted(x):
    return tuple(v+len(x)-1-i for i, v in enumerate(x))


def score(a, q, f0, tail):
    n = len(a)
    offset = int(not tail)
    W = (a[i]-a[-1-l]+1+2*n for i in range(offset, q+offset)
         for l in range(1, q+1))
    return F(prod(max(f0*n, w) for w in W), (f0*n)**(q*q))


def test(a, q, f0):
    n = len(a)
    M = n-1-2*(q+1)
    assert M >= 2*q
    groups = {}
    extra = mixed = paths = 0
    numerator = score(a, q, f0, True)
    for b in product(*(range(y, x) for x, y in zip(a, a[1:]))):
        mid = b[q+1:-q-1]
        c = sum(mid)//M
        x = [a[i]-c+n for i in range(q)]
        y = [1-a[-1-l]+c+n for l in range(q+1)]
        u, v = [F(0)]*q, [F(0)]*(q+1)
        active = 0
        for i, l in product(range(q), range(1, q+1)):
            w = x[i]+y[l]
            assert b[i]-b[-1-l]+1+2*(n-1) == (b[i]-c+n)+(-b[-1-l]+c+n)-1
            if w > f0*n:
                u[i] += F(x[i], q*w)
                v[l] += F(y[l], q*w)
                active += 1
        assert sum(u)+sum(v) == F(active, q)
        v[0] = v[1]
        assert 1 >= u[0] and all(i >= j for i, j in zip(u, u[1:]))
        assert 1 >= v[0] and all(i >= j for i, j in zip(v, v[1:]))
        assert sum(u)+sum(v) <= F(active, q)+1
        assert y[0] >= -b[-1]+c+n
        extra += v[0] > 0
        mixed += 0 < active < q*q
        paths += 1
        wt = prod(t-z for t, z in combinations(b, 2))
        mass, value = groups.get(mid, (0, F(0)))
        groups[mid] = (mass+wt, value+wt*numerator/score(b, q, f0, True))
    # Exponent g=q clears the score denominator. Square after Schwarz.
    # The prefix product from Three (6) costs at most R per index.
    R = F(M+1, M-2*q+1)
    c0 = F(n-1, n)*(1+F(1, f0*(n-1)))
    assert R*c0**(2*q) >= 1
    bound = R*(R*c0**(2*q))**q
    for mass, value in groups.values():
        assert value**2 <= bound*mass**2
    return paths, len(groups), extra, mixed


if __name__ == "__main__":
    rng = Random(435180)
    checks = [0]*4
    lifts = 0
    for q in range(1, 5):
        for _ in range(60):
            n = 4*q+3+rng.randrange(3)
            gaps = [0]*n
            for i in rng.sample(range(n-1), 3):
                gaps[i] = rng.randrange(1, 7)
            row = tuple(sum(gaps[i:]) for i in range(n))
            for f0 in (4, 5):
                counts = test(shifted(row), q, f0)
                checks = [x+y for x, y in zip(checks, counts)]
                full = (row[0]+rng.randrange(10),)+row
                V = score(shifted(row), q, f0, True)
                U = score(shifted(full), q, f0, False)
                assert F(n, n+1)**(q*q) <= U/V <= F(n+1, n)**(q*q)
                lifts += 1
    assert min(checks) > 0
    print("Ordinary steps, conditional laws, positive added coefficients, mixed activity:",
          *checks)
    print("Endpoint corrections:", lifts)
