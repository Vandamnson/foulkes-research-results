#!/usr/bin/env python3
"""Exact coupled-basis tests of the two-site estimate in Pairs.md.

As in site-occupation-bounds/angular.py use a product of two binary forms.
Build all relevant weights independently, keeping the signs of adjacent
matrix elements. Check positivity on arbitrary superpositions over spins.
"""
from fractions import Fraction as F
from math import comb, factorial, prod


def coupled(u, v, q, m):
    # u,v are twice the separate spins. Apply J_-^(q-m)/(q-m)! to
    # (xw-yz)^d x^(u-d) z^(v-d) and use raw integer coordinates.
    d = (u+v)//2-q
    b = q-m
    z = {}
    for p in range(max(0, b-v+d), min(b, u-d)+1):
        w = comb(u-d, p)*comb(v-d, b-p)
        for r in range(d+1):
            i = r+p
            z[i] = z.get(i, 0)+(-1)**r*w*comb(d, r)
    return z


def tables(u, v, m):
    first = max(abs(u-v)//2, m)
    last = (u+v)//2
    lower = last-m
    basis = {q: coupled(u, v, q, m) for q in range(first, last+1)}
    ks = range(max(0, lower-v), min(lower, u)+1)
    assert len(ks) == len(basis)
    norms, adj = {}, {}
    w, h = {}, {}
    for i in ks:
        j = lower-i
        w[i] = prod(factorial(a) for a in (u-i, i, v-j, j))
        h[i] = (u-v)//2-i+j
    for q, b in basis.items():
        norms[q] = sum(w[i]*b.get(i, 0)**2 for i in ks)
        assert norms[q] > 0
        for p, a in basis.items():
            if p > q:
                continue
            t = [w[i]*b.get(i, 0)*a.get(i, 0) for i in ks]
            z = sum(h[i]*c for i, c in zip(ks, t))
            if p == q:
                delta = F(u*(u+2)-v*(v+2), 4)
                assert F(z, norms[q]) == (m*delta/(q*(q+1)) if q else 0)
                if m == 0:
                    assert all((u+1)*x <= (2*q+1)*norms[q] for x in t)
            else:
                assert sum(t) == 0
                if q-p > 1:
                    assert z == 0
                else:
                    adj[q] = z
    return norms, adj


def test(u, v):
    ns, adj = tables(u, v, 0)
    count = comparisons = 0
    first = min(ns)
    for L in range(1, (u+v)//2+2):
        t, e = tables(u, v, L)
        for q, x in e.items():
            y = adj[q]
            # Equation (3), including the relative sign.
            assert x*y >= 0
            assert x*x*ns[q]*ns[q-1]*q*q == y*y*t[q]*t[q-1]*(q*q-L*L)
            comparisons += 1
        for T in (u+v, u+v+2, 3*(u+v)+16):
            # Check (1) as positive definiteness of a tridiagonal difference
            # by rational LDL pivots. Use a fixed bit-length logarithmic bound.
            C = 8*(L+1)**2*(1+(T+2).bit_length())**2
            delta = F(u*(u+2)-v*(v+2), 4)
            pivot = None
            for q in ns:
                a = F(T, 2)
                b = T if q < L else a+L*delta/(q*(q+1))
                diag = C*(a+1)-b
                if q > first:
                    # Subtract the square of the normalized off-diagonal.
                    if q in e:
                        z = F(ns[q]*ns[q-1], t[q]*t[q-1])
                        # Work in the unnormalized input basis. The ratio
                        # sqrt(z) need not be rational. Use an upper bound
                        # by dropping the cancellation in this one entry.
                        assert z > 0
                        assert e[q]*adj[q] >= 0
                        assert e[q]*e[q]*z <= adj[q]*adj[q]
                    cross = F(C**2*adj[q]**2, ns[q]*ns[q-1])
                    diag -= cross/pivot
                assert diag > 0
                pivot = diag
            count += 1
    return count, comparisons


if __name__ == "__main__":
    counts = [test(u, v) for u in range(21) for v in range(u % 2, 21, 2)]
    print("pairs of separate spins", len(counts))
    print("positive tridiagonal comparisons", sum(c for c, _ in counts))
    print("signed adjacent entries", sum(c for _, c in counts))
