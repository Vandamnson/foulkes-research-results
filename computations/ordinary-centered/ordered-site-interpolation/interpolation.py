#!/usr/bin/env python3
"""Check small record shifts and the interpolation step on incidence points."""

from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, sqrt


def shifts():
    count = 0
    worst = 0.
    for k in (1, 2, 3, 11, 50, 121, 500):
        v = (1., 0.)
        for t in range(1, 601):
            c, s = sqrt(t/(t+k)), sqrt(k/(t+k))
            w = (v[0]*c-v[1]*s, v[0]*s+v[1]*c)
            d = sqrt(t+k)*(v[0]*w[0]+v[1]*w[1])
            worst = max(worst, abs(d-sqrt(t)), abs((t+k)-d*d-k))
            v = w
            count += 1
    assert worst < 1e-9
    print("record transitions", count, "error below 1e-9")


def sign(p):
    return (-1)**sum(a > b for i, a in enumerate(p) for b in p[i+1:])


def trial(n, m, alternating):
    # Two rows of X at the points (1,t). One row of Y dual to the
    # top coefficient in interpolation, in the annihilator of X.
    ts = tuple(range(1, n+1))
    ys = tuple(Q((-1)**(n-t), factorial(t-1)*factorial(n-t)) for t in ts)
    assert sum(ys) == sum(t*y for t, y in zip(ts, ys)) == 0
    # Build Lagrange polynomials in increasing degree, then homogenize.
    forms = []
    for i in range(m):
        c = [Q(1)]
        for j in range(n):
            if j == i:
                continue
            t = ts[j]
            c = [(v-t*w)/(ts[i]-t) for v, w in zip([0]+c, c+[0])]
        assert len(c) == n
        forms.append(c)

    def eval_form(c, t):
        return sum(x*t**d for d, x in enumerate(c))

    vals = [[eval_form(c, t) for t in ts] for c in forms]
    assert vals == [[int(i == j) for j in range(n)] for i in range(m)]
    # f uses a Vandermonde on the trailing sites for the sign, or 1.
    # The polynomial example here tests evaluation and character only.
    first = tuple(range(m))
    total = 0
    identity = None
    hit = 0
    for p in permutations(range(n)):
        v = Q(1)
        for i in first:
            v *= vals[i][p[i]]
        if not v:
            continue
        hit += 1
        y = ys[p[0]]**(n-1)
        if alternating:
            for i in range(m, n):
                for j in range(i+1, n):
                    y *= ts[p[i]]-ts[p[j]]
        if identity is None:
            identity = y
        total += y*v*(sign(p) if alternating else 1)
    assert identity and total == factorial(n-m)*identity
    assert hit == factorial(n-m)
    return hit


def gaps():
    # Small numerical version of the gap selection in Section 4.
    cases = 0
    for j in range(1, 6):
        D = 4*j
        for parts in product(range(2*j-1, 3*j+2), repeat=j-1):
            if tuple(sorted(parts, reverse=True)) != parts:
                continue
            v = (8*j,) + parts + (0,)
            assert any(min(v[i], 3*j)-max(v[i+1], 2*j) >= 1
                       for i in range(j))
            cases += 1
    print("cut choices", cases)


if __name__ == "__main__":
    shifts()
    nterms = [trial(n, m, s) for n in range(3, 8)
              for m in range(1, n) for s in (False, True)]
    print("character projections", len(nterms), "surviving terms", sum(nterms))
    gaps()
