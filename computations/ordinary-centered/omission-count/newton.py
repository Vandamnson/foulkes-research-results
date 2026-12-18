"""Compute the small Schur coefficients in (18) by Newton recursion."""
from collections import Counter
from functools import cache
from math import factorial, prod


def partitions(n, maximum):
    if not n:
        yield ()
    for i in range(min(n, maximum), 0, -1):
        for tail in partitions(n-i, i):
            yield (i,) + tail


@cache
def power(shape, degree, r):
    # Multiply the Weyl alternant in r letters by the indicated power sum.
    beta = [x+r-i-1 for i, x in enumerate(shape+(0,)*(r-len(shape)))]
    out = []
    for i, v in enumerate(beta):
        v += degree
        if v in beta:
            continue
        j = i
        while j > 0 and beta[j-1] < v:
            j -= 1
        new = beta[:j]+[v]+beta[j:i]+beta[i+1:]
        parts = tuple(x-r+t+1 for t, x in enumerate(new) if x-r+t+1)
        out.append((parts, (-1)**(i-j)))
    return out


def multiply(values, degree, r):
    out = Counter()
    for shape, n in values.items():
        for mu, sign in power(shape, degree, r):
            out[mu] += n*sign
    return {shape: c for shape, c in out.items() if c}


@cache
def coefficients(i, k, exterior):
    if i == 0:
        return {(): 1}
    scale = factorial(k-1)
    out = Counter()
    for j in range(1, i+1):
        earlier = coefficients(i-j, k, exterior)
        sign = (-1)**(j-1) if exterior else 1
        for h in range(k):
            for mu in partitions(h, h):
                denominator = prod(t**n*factorial(n) for t,n in Counter(mu).items())
                assert scale % denominator == 0
                multiplier = sign*(scale//denominator)
                v = earlier
                for t in mu:
                    v = multiply(v, j*t, i)
                for shape, c in v.items():
                    out[shape] += multiplier*c
    assert all(c >= 0 and c % (scale*i) == 0 for c in out.values())
    return {shape: c//(scale*i) for shape,c in out.items() if c}


def low(i, k, w):
    return coefficients(i, k, w % 2 == 0)

