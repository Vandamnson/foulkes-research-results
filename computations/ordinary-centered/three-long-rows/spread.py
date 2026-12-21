"""Rational exponential moments of the positive-part pair statistic."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
from interlace import box, delta


def score(a, q, F0):
    j = len(a)
    num = [a[i]-a[j-1-l]+1+2*j for i in range(q) for l in range(q)]
    return F(prod(max(F0*j, x) for x in num), (F0*j)**(q*q))


def check(a, q, F0):
    j = len(a)
    g = q
    M = j-1-2*q
    assert M >= 2*g
    base = score(a, q, F0)
    out = dict()
    mixed = 0
    for b in box(a):
        mid = b[q:-q]
        c = sum(mid)//M
        x = [t-c+j for t in a[:q]]
        y = [1-t+c+j for t in a[-q:][::-1]]
        xp = [t-c+j for t in b[:q]]
        yp = [-t+c+j for t in b[-q:][::-1]]
        u, v = [F(0)]*q, [F(0)]*q
        A = 0
        for i, l in product(range(q), repeat=2):
            W = x[i]+y[l]
            assert W == a[i]-a[j-1-l]+1+2*j
            assert xp[i]+yp[l]-1 == b[i]-b[j-2-l]+1+2*(j-1)
            if W > F0*j:
                A += 1
                u[i] += F(x[i], W*q)
                v[l] += F(y[l], W*q)
        assert sum(u)+sum(v) == F(A, q)
        assert u == sorted(u, reverse=True) and v == sorted(v, reverse=True)
        mixed += 0 < A < q*q
        wt = delta(b)
        mass, val = out.get(mid, (0, F(0)))
        out[mid] = (mass+wt, val+wt*base/score(b, q, F0))
    # Keep the exact normalization, the cutoff correction and the largest
    # factor from (6), and square the Cauchy-Schwarz bound.
    cost = F(j-1, j)*(1+F(1, F0*(j-1)))
    bound = cost**(2*g*q)*F(M+1, M-2*g+1)**q
    assert bound >= 1
    for mass, val in out.values():
        assert (val/mass)**2 <= bound
    return len(out), mixed


rng = Random(445107)
parents = groups = mixed = 0
for q in (1, 2, 3, 4):
    j = 4*q+1
    for _ in range(80):
        steps = [1]*(j-1)
        for i in rng.sample(range(j-1), 3):
            steps[i] += rng.randrange(1, (8 if q == 1 else 5)+1)
        a = tuple(sum(steps[i:]) for i in range(j))
        for F0 in (4, 5):
            g, m = check(a, q, F0)
            groups += g
            parents += 1
            mixed += m
assert mixed
print("Parent and cutoff pairs, conditional middle laws:", parents, groups)
print("Child evaluations with both active and inactive pairs:", mixed)
