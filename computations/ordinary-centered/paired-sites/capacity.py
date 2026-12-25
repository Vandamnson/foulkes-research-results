"""Dimensions, cyclic orbits, exponent margins and central character arithmetic."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb
from random import Random


def G(t):
    return comb(2*t-2, t-1)


def B(t):
    return comb(2*t, t+1)


def D(t):
    return comb(2*t-1, t)


def L(t):
    return comb(2*t-3, t-2)


def missing(d):
    return sum(comb(2*d-h-2, d-3)*((h+1)//2) for h in range(d+2))


def count(d):
    # Count actual strings by fixing exponents of the last d-2 coordinates.
    strings = Counter()
    orbits = Counter()
    for m in combinations_with_replacement(range(d), d+1):
        strings[tuple(x for x in m if x >= 2)] += 1
        e = tuple(m.count(x) for x in range(d))
        orbits[min(e[i:]+e[:i] for i in range(d))] += 1
    assert len(strings) == comb(2*d-1, d+1)
    assert set(orbits.values()) == {d}
    assert sum(n//2 for n in strings.values()) == missing(d)
    print("dimension", d, "strings", len(strings), "missed", missing(d),
          "orbits", len(orbits))


for d in range(3, 10):
    count(d)
minimum = 100
pairs = 0
for d in range(3, 201):
    K = missing(d)
    assert 2*K >= D(d)
    assert K >= B(d-1) and K+int(d == 3) > d*(d-1)
    for r in range(2, d):
        assert D(d)-d >= D(r)
        assert L(d)-d >= (L(r) if r > 2 else 0)
        assert G(d)-1 >= G(r)
        assert B(d) > 2*B(r)
        for l in {1, 2, B(r)//2, B(r)}:
            assert B(d)-B(r) >= l
            assert l == 1 or comb(l, 2)*(B(d)-B(r)) >= l
            assert l*(K-l+1) >= K
            gain = G(d)-G(r)+l*(B(d)-l-B(r)+1)-(d*d-1)-2
            assert gain >= 5
            minimum = min(gain, minimum)
        pairs += 1
print("core pairs", pairs, "least exponent margin", minimum)
assert minimum == 5

rng = Random(52121)
for _ in range(5000):
    l, g = rng.randint(1, 8), rng.randint(1, 100)
    d = g+rng.randint(4, 8)
    a = rng.randrange(10**6, 10**9)
    np, nq = a//2-10000, a//2-2000
    residual_y = rng.randrange(1000)
    residual_z = rng.randrange(residual_y+1)
    h = nq+residual_y
    rest = nq+residual_z
    z = 0 if l == 1 else residual_z
    lp, lq = rng.randrange(1000), rng.randrange(1000)
    sites = a-np-nq-z+lp+l*lq
    x = np+g-lp
    q = nq+z-l*lq
    assert sites+x+q == a+g
    y0 = h-nq-z+l*lq
    z0 = rest-nq-z+l*lq
    assert (y0+q, z0+q) == (h, rest)
    old = (d-1)*sites+y0+z0
    final = (d-1)*(a+g)+h+rest
    assert old+(d-1)*x+(d+1)*q == final
    assert (x-q-old+final) % d == 0
print("5000 site, two row weights and residue checks")
for a in (102, 1201, 10000, 50001):
    g = 2-a % 2
    d = g+3
    c = a+d-1
    E = 2*(a//100)
    assert c % 2 == 0
    h = (a+3*(d-1)+E)//2
    assert h <= a-4 and 2*h == a+3*(d-1)+E
    assert (c+2)*h+c*(a-4-h)+c-E == a*(a+g)
    assert 2*a+2*h-E == 3*c
    print("family parameters only, a g E h", a, g, E, h)
