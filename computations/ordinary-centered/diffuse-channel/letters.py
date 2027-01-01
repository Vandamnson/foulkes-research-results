#!/usr/bin/env python3
"""Checks for the replacement of z and the site labels in Tags.md."""

from math import acos, sqrt, comb
from cmath import exp
from itertools import combinations, permutations, product
from collections import defaultdict
from fractions import Fraction as F


def replacement(g, a, D):
    d = (1 - F(1, g))*D/(a - D)
    v = [1+d]*(g-1) + [1-(g-1)*d]
    assert min(v) > 0 and sum(v) == g
    assert all((a-D)*weight + D*(g-1)*(i == g-1) == a-F(D, g)
               for i, weight in enumerate(v))

    def mono(i, n):
        return tuple(n*int(j == i) for j in range(g))

    def image(q):
        if q == 1:
            return {mono(i, g): sqrt(weight/g) for i, weight in enumerate(v)}
        return {mono(g-1, g-1+q): 1.0}

    qs = (0, 1, 4, 6, 9, 11, 13, 15)
    inv = {}
    for q in qs:
        assert abs(sum(x*x for x in image(q).values())-1) < 1e-13
        for t, x in image(q).items():
            assert t not in inv and sum(t) == g-1+q
            inv[t] = (q, x)
    trials = 0
    for q in qs:
        for i in range(g):
            for j in [None] + [l for l in range(g) if l != i]:
                s = defaultdict(float)
                for t, x in image(q).items():
                    w = list(t)
                    w[i] += 1
                    f = sqrt(w[i])
                    if j is not None:
                        if not w[j]:
                            continue
                        f *= sqrt(w[j])
                        w[j] -= 1
                    if tuple(w) in inv:
                        k, y = inv[tuple(w)]
                        s[k] += x*f*y
                if i == g-1 and j is None and q == 0:
                    s[1] -= sqrt(v[-1])
                assert max(map(abs, s.values()), default=0) < 1e-12
                trials += 1
    return trials


def phase_check():
    trials = 0
    for A, Q in [(25, 5), (129, 6), (257, 8), (4096, 16)]:
        u = [1., 1.]
        for t in range(1, 1001):
            b = [sqrt(t+A), sqrt(t+A+Q)]
            r = 2*sqrt(t)
            v = [u[k] * exp(1j*(-1)**k*acos(
                (r*r + b[k]**2 - b[1-k]**2)/(2*r*b[k]))) for k in range(2)]
            c = sum(b[k]*v[k]*u[k].conjugate() for k in range(2))/2
            assert abs(c - sqrt(t)) < 1e-11
            assert abs(sum(x*x for x in b)/2 - abs(c)**2 - A-Q/2) < 1e-9
            u = v
            trials += 1
    return trials


def tags():
    n, s, R, B, L, M, q0, Q = 5, 2, 2, 3, 7, 5, 12, 10
    labels = [tuple(v for i in x for v in (L*i, L*(R-i)))
              for x in product(range(R+1), repeat=2)]
    assert len(set(map(sum, labels))) == 1
    assert L > B+2 and Q > M+2 and q0 > M+2
    # A coordinate is decoded from the interval enlarged at both ends by one.
    def decode(A, width, max_index):
        out = {}
        for i in range(max_index+1):
            for j in range(-1, width+2):
                assert i*A+j not in out
                out[i*A+j] = i
        return out
    decode(L, B, R)
    decode(Q, M, 1)
    seen = set()
    for subset in combinations(labels, s):
        for place in permutations(range(n), s):
            for branches in product(range(2), repeat=s):
                nu = [None]*n
                for i, t in enumerate(place):
                    nu[t] = (subset[i], q0+Q*branches[i])
                key = tuple(nu)
                assert key not in seen
                seen.add(key)
    count = comb(len(labels), s)*comb(n, s)*2*2**s
    assert count == len(seen)
    return count


def powers():
    # Units of 1/1000 in the exponents. All strict tests allow subpower factors.
    assert 1000-2*100+3*3+3 < 898
    assert 1000-140+3+3 < 898
    assert max(2000-560, 2000-100-280+6, 1000+6) < 1640
    assert max(580+9+3, 2*580+18, 2*580+9) < 1710
    assert 580+9+3 < 898
    assert 2*860 > 1715 and 1715-997 < 860
    assert 898 > 875 and 580 > 560 > max(550, 540, 310)


if __name__ == "__main__":
    print("compressed matrix columns", sum(replacement(g, 10**5, D)
          for g in range(1, 15) for D in (1, 127, 1000)))
    print("derivative phase checks", phase_check())
    print("decoded tag configurations", tags())
    powers()
    print("exponent comparisons passed")
