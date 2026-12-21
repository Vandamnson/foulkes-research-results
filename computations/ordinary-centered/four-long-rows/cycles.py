"""Exact cycle coefficients, adaptive stopping, and ordinary multiplicities."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product, permutations
from math import prod, factorial
from collections import Counter


def parts(v, m, cap):
    if m == 0:
        if not v:
            yield ()
        return
    for i in range((v+m-1)//m, min(cap, v)+1):
        for x in parts(v-i, m-1, i):
            yield (i,)+x


@cache
def child(a):
    return tuple(product(*(range(y, x+1) for x, y in zip(a, a[1:]))))


@cache
def dim(a):
    f = prod((F(a[i]-a[j]+j-i, j-i)
              for i, j in combinations(range(len(a)), 2)), start=F(1))
    assert f.denominator == 1
    return int(f)


@cache
def balanced(a, d):
    if len(a) == 1:
        return int(a == (d,))
    return sum(balanced(c, d) for c in child(a) if sum(c) == (len(a)-1)*d)



@cache
def signed(n):
    return [(v, (-1)**sum(x > y for i, x in enumerate(v) for y in v[i+1:]))
            for v in permutations(range(n))]


@cache
def weights(total, cycles, caps):
    # Coefficients of h_total on the cycles. Variable z_i stands for
    # the common phase raised to the length of the corresponding cycle.
    if not cycles:
        return ((),) if total == 0 else ()
    return tuple((u,)+x for u in range(min(total//cycles[0], caps[0])+1)
                 for x in weights(total-u*cycles[0], cycles[1:], caps[1:]))


@cache
def extract(rows, cycles, caps):
    # Coefficient of a product of complete homogeneous functions.
    if len(rows) == 1:
        return int(rows[0] == sum(l*w for l, w in zip(cycles, caps)))
    return sum(extract(rows[1:], cycles, tuple(v-u for v, u in zip(caps, x)))
               for x in weights(rows[0], cycles, caps))


@cache
def trace(a, d, cycles):
    # Jacobi-Trudi with coefficients extracted directly in the cycle variables.
    b = tuple(i for i in a if i)
    total = 0
    for perm, sign in signed(len(b)):
        degrees = sorted(b[i]-i+h for i, h in enumerate(perm))
        if degrees[0] >= 0:
            total += sign*extract(tuple(v for v in degrees if v), cycles,
                                  (d,)*len(cycles))
    return total


@cache
def stop(a, d, cycles, p):
    # Return the unnormalized stopped trace and counts by stopping rank.
    n = len(a)
    if cycles[-1] > 1 or n <= p or 2*p*a[p-1] >= n*d:
        return trace(a, d, cycles), frozenset([n])
    total = 0
    ranks = set()
    for c in child(a):
        if sum(c) != (n-1)*d:
            continue
        value, seen = stop(c, d, cycles[:-1], p)
        total += value
        ranks.update(seen)
    return total, frozenset(ranks)


def z(c):
    return prod(x**i*factorial(i) for x, i in Counter(c).items())


shapes = cases = multistop = negatives = positives = ordinary = four = exact = 0
invariants = {}
for n, d in product(range(2, 7), range(1, 6)):
    if n*d > 21:
        continue
    types = [tuple(l for l in c if l) for c in parts(n, n, n)]
    for a in parts(n*d, n, n*d):
        K = balanced(a, d)
        assert trace(a, d, (1,)*n) == K
        shapes += 1
        inv = F(0)
        for c in types:
            tr = trace(a, d, c)
            assert abs(tr) <= K
            inv += F(tr, z(c))
            if c[0] == 1:
                continue
            assert n-len(c) == sum(v-1 for v in c)
            cases += 1
            negatives += tr < 0
            positives += tr > 0
            for p in range(2, min(n, 4)+1):
                value, ranks = stop(a, d, c, p)
                assert value == tr
                multistop += len(ranks) > 1
        assert inv.denominator == 1 and inv >= 0
        invariants[n, d, a] = int(inv)
for (a, b, shape), value in invariants.items():
    if a >= b or b < 2 or (b, a, shape+(0,)*(b-a)) not in invariants:
        continue
    target = invariants[b, a, shape+(0,)*(b-a)]
    assert 0 <= value <= target
    exact += 1
    four += a >= 4 and shape[3] > 0
    ordinary += value > 0
assert multistop > 0 and four > 0
print("Labels and nonidentity cycle traces:", shapes, cases)
print("Positive and negative nonidentity traces:", positives, negatives)
print("Adaptive identities using more than one stopping rank:", multistop)
print("Ordinary comparisons, positive source, at least four parts:", exact, ordinary, four)
