"""Exact radial products, cycle exponent counts and Laplace expansions."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product, permutations
from math import prod, comb
from random import Random


def partitions(n, hi):
    if n == 0:
        yield ()
    for j in range(1, min(n, hi)+1):
        for c in partitions(n-j, j):
            yield (j,)+c


def checks(c):
    m = sum(c)
    r = m-len(c)
    x = [F(2*sum(c[:i])+l, 2*m) for i, l in enumerate(c)]
    # For every chosen point multiply the cross-cycle radial losses.
    # Integral of log(4/|y-x|) on [0,1] is bounded by log(8e) < log(24).
    for i in range(len(c)):
        loss = prod((2/abs(x[i]-v))**l for j, (l, v) in enumerate(zip(c, x)) if j != i)
        assert loss < 24**m
    counts = 0
    for hit in product(*(range(v+1) for v in c)):
        t = sum(hit)
        if t < 2 or t == m:
            continue
        # Lower bound in the case of many moved sites.
        e = sum(t*(l-1)+1 if not h else t*max(0, l-h-1)
                for l, h in zip(c, hit))
        assert e >= t*r+len(c)-t*t-t
        # In the clustered case there must be a spare fixed point.
        if max(hit) == 1 and any(not h and l == 1 for l, h in zip(c, hit)):
            clustered = (sum(t*(l-1)+(1 if not h else 0)
                             for l, h in zip(c, hit))-1+t)
            assert clustered == t*r+len(c)-1
        counts += prod(comb(l, h) for l, h in zip(c, hit))
    assert counts == 2**m-m-2
    return counts


def vand(x):
    return prod(a-b for a, b in combinations(x, 2))


@cache
def signs(n):
    return tuple((p, (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:]))
                 for p in permutations(range(n)))


def schur(exps, w):
    return F(sum(s*prod(w[p[i]]**x for i, x in enumerate(exps))
                 for p, s in signs(len(w))), vand(w))


def dim(exps):
    return F(vand(exps), vand(tuple(reversed(range(len(exps))))))


def split(a, w, t):
    m = len(a)
    A = tuple(x+m-i-1 for i, x in enumerate(a))
    u, v = A[:t], A[t:]
    ratio = prod(F(j-i, A[i]-A[j]) for i in range(t) for j in range(t, m))
    assert dim(u)*dim(v) == dim(A)*ratio
    degree = lambda r: sum(r)-comb(len(r), 2)
    assert degree(u)+degree(v) == sum(a)+t*(m-t)
    lhs = schur(A, w)/dim(A)
    rhs = F(0)
    for S in combinations(range(m), t):
        b = tuple(w[i] for i in S)
        c = tuple(x for i, x in enumerate(w) if i not in S)
        rhs += (ratio*schur(u, b)*schur(v, c) /
                (dim(u)*dim(v)*prod(x-y for x in b for y in c)))
    assert lhs == rhs


types = subsets = splits = 0
for n in range(3, 15):
    for c in partitions(n, n):
        subsets += checks(c)
        types += 1

rng = Random(2761)
for m in range(3, 8):
    for _ in range(16):
        a = sorted((rng.randrange(12) for _ in range(m)), reverse=True)
        w = tuple(rng.sample([i for i in range(-13, 14) if i], m))
        for t in range(2, m):
            split(a, w, t)
            splits += 1
print("Cycle types and distinguished subsets with exponent accounting:", types, subsets)
print("Exact normalized Laplace expansions with signed variables:", splits)
