"""Exact balanced traces from cycle alphabets and restriction at fixed slots."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product
from math import prod, factorial


def parts(n, top, length):
    if length == 0:
        if n == 0:
            yield ()
        return
    for x in range(min(top, n), (n+length-1)//length-1, -1):
        for tail in parts(n-x, x, length-1):
            yield (x,)+tail


@cache
def comps(d, r):
    if r == 1:
        return ((d,),)
    return tuple((i,)+v for i in range(d+1) for v in comps(d-i, r-1))


@cache
def coeff(n, d, cycles):
    # Cauchy coefficient in product h_d(X^c), one factor per cycle.
    out = Counter({(0,)*n: 1})
    for c in cycles:
        nxt = Counter()
        exps = [tuple(c*x for x in t) for t in comps(d, n)]
        for v, f in out.items():
            for t in exps:
                nxt[tuple(x+y for x, y in zip(t, v))] += f
        out = nxt
    return out


@cache
def signs(n):
    return [(p, (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:]))
            for p in permutations(range(n))]


@cache
def trace(a, d, cycles):
    n = len(a)
    poly = coeff(n, d, cycles)
    return sum(sign*poly[tuple(a[i]-i+p[i] for i in range(n))]
               for p, sign in signs(n))


@cache
def children(a, d):
    return tuple(x for x in product(*(range(y, z+1) for z, y in zip(a, a[1:])))
                 if sum(x) == sum(a)-d)


@cache
def balanced(a, d):
    if len(a) == 1:
        return int(a[0] == d)
    return sum(balanced(c, d) for c in children(a, d))


def z(cycles):
    return prod(c**t*factorial(t) for c, t in Counter(cycles).items())


ordinary = {}
shapes = entries = fixed = exact = 0
for n, d in product(range(2, 6), range(1, 5)):
    types = [tuple(x for x in c if x) for c in parts(n, n, n)]
    for a in parts(n*d, n*d, n):
        k = balanced(a, d)
        assert k == trace(a, d, (1,)*n) and k > 0
        shapes += 1
        multiplicity = F(0)
        for cycles in types:
            tr = trace(a, d, cycles)
            assert abs(tr) <= k
            entries += 1
            multiplicity += F(tr, z(cycles))
            if cycles[-1] == 1:
                child = sum(trace(c, d, cycles[:-1]) for c in children(a, d))
                assert tr == child
                fixed += 1
        assert multiplicity.denominator == 1 and multiplicity >= 0
        ordinary[n, d, a] = int(multiplicity)
for (a, b, shape), source in ordinary.items():
    if 2 <= a < b <= 4:
        target = ordinary[b, a, shape+(0,)*(b-a)]
        assert target >= source
        exact += 1
print("Positive balanced dimensions:", shapes)
print("Cycle traces and fixed-slot branch identities:", entries, fixed)
print("Small ordinary comparisons across both orientations:", exact)
