"""Small exact tests in the algebra of binary covariants.

A form of degree n has entries indexed by the exponent of the
second variable, in the ordinary monomial basis.
"""
from math import comb, factorial
from random import Random


def mono(d, j):
    return [int(i == j) for i in range(d+1)]


def mul(p, q):
    r = [0] * (len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i+j] += a*b
    return r


def power(p, n):
    result = [1]
    for _ in range(n):
        result = mul(result, p)
    return result


def add(p, q, factor=1):
    assert len(p) == len(q)
    return [x + factor*y for x, y in zip(p, q)]


def deriv(p, i, j):
    deg = len(p)-1
    return [p[h] * comb(deg-h, i) * comb(h, j) * factorial(i) * factorial(j)
            for h in range(j, deg-i+1)]


def pair(p, q, k):
    r = [0] * (len(p)+len(q)-1-2*k)
    for j in range(k+1):
        r = add(r, mul(deriv(p, k-j, j), deriv(q, j, k-j)),
                (-1)**j * comb(k, j))
    return r


def c(f, n):
    result = [0] * (n+1)
    for i in range(1, n):
        result = add(result, mul(f[i], f[n-i]), (-1)**i)
    return result


def independent(rows):
    pivots = {}
    for a in rows:
        for i in sorted(pivots):
            if a[i]:
                b = pivots[i]
                a = [b[i]*x-a[i]*y for x, y in zip(a, b)]
        pos = next((i for i, x in enumerate(a) if x), None)
        if pos is not None:
            pivots[pos] = a
    return len(pivots)


x, y = [1, 0], [0, 1]
f = {1: x, 2: power(y, 2), 3: [-1, 0, 0, 0]}
C = c(f, 4)
D = pair(C, power(x, 2), 2)
assert pair(C, C, 4)[0]
costs = {}
for i in range(1, 25):
    jac = [mul(f[2], mono(2*i, j)) for j in range(2*i+1)]
    jac += [mul(f[1], mono(2*i+1, j)) for j in range(2*i+2)]
    assert independent(jac) == 2*i+3
    probes = []
    for h in range(i):
        test = mul(C, mul(power(D, h), power(x, 2*i-2-2*h)))
        probes.append([pair(mono(2*i+2, j), test, 2*i+2)[0]
                       for j in range(2*i+3)])
        k = i + 1 + h
        costs[k] = costs.get(k, 0) + 1
    assert independent(probes) == i
assert all(costs[k] == k // 2 for k in range(2, 26))
print('Jacobian and paired ranks at one specialization for i=1..24')
print('numbers at costs 4,6,...,50:', [costs[k] for k in range(2, 26)])

rng = Random(142)
n = 20
f = {i: [rng.randrange(-3, 4) for _ in range(i+1)] for i in range(1, n)}
for v in (x, y, [2, -3]):
    g = {}
    for i in range(1, n):
        val = [0] * (i+1)
        for h in range(i):
            val = add(val, mul(power(v, h), f[i-h]),
                      factorial(n)**h // factorial(h))
        g[i] = val
    for i in range(2, n+1):
        assert c(f, i) == c(g, i)
print('F(t)F(-t) unchanged through degree 20 at three translations')

f = {1: x, 2: power(y, 2), 3: [0]*4, 4: [0]*5, 5: mono(5, 1)}
triple = add(add(power(f[2], 3), mul(power(f[1], 2), f[4]), 3),
             mul(mul(f[1], f[2]), f[3]), -3)
seed = pair(pair(triple, c(f, 6), 5), power(x, 2), 2)[0]
assert seed
print('seven-site invariant evaluation:', seed)
