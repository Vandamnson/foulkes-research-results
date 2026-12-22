"""Cost-graded comparison of (23)-(26) on two blocks of fixed letters."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import prod
from pathlib import Path
from sys import path
path.insert(0, str(Path(__file__).resolve().parents[1]/"two-boundaries"))
from pairs import schur, groups, dim
from strips import parts, transpose, principal
assert __debug__


def times(a, b, cap):
    out = defaultdict(int)
    for (x, i, j, k), s in a.items():
        for (w, l, m, r), t in b.items():
            if i+j+k+l+m+r <= cap:
                out[tuple(u+v for u, v in zip(x, w)), i+l, j+m, k+r] += s*t
    return out


@cache
def pairpoly(p, q):
    # Coefficients in t in the order of increasing second choices.
    c = transpose(p)
    seq = [Q(1)]
    for i, length in enumerate(p):
        for j in range(length):
            d = 1-q**(length+c[j]-i-j-1)
            seq = [(q**i*u+q**j*v)/d for u, v in zip(seq+[0], [0]+seq)]
    return seq


def direct(g, y, w, q, cap):
    out = {((0,)*g, 0, 0, 0): 1}
    for i, j, letters in [(0, 0, (1,)), *groups(y, w, cap)]:
        for x in product(range(2), repeat=g):
            p = i+j+sum(x)
            if p == 0 or (p == 1 and not i+j):
                continue
            for a in letters:
                block = {}
                for k in range(cap//(p-1+i+j)+1):
                    value = a**k*principal((k,) if p%2 else (1,)*k, q)
                    block[tuple(k*v for v in x), i*k, j*k, k*(p-1)] = value
                out = times(out, block, cap)
    return out


def paired(g, y, w, q, cap):
    out = {((), 0, 0, 0): 1}
    for x in product(range(2), repeat=g):
        p = sum(x)
        if p >= 2:
            block = {((), 0, 0, k*(p-1)): principal((k,) if p%2 else (1,)*k, q)
                     for k in range(cap//(p-1)+1)}
            out = times(out, block, cap)
    for i, j, letters in groups(y, w, cap):
        for x in product(range(2), repeat=g-1):
            p = i+j+sum(x)
            block = defaultdict(int)
            for k in range(cap//(p-1+i+j)+1):
                for omega in parts(k):
                    if len(omega) <= len(letters):
                        value = schur(omega, letters)
                        for v, a in enumerate(pairpoly(omega if p%2 else transpose(omega), q)):
                            block[(), i*k, j*k, k*(p-1)+v] += value*a
            out = times(out, block, cap)
    return out


@cache
def straighten(alpha, x):
    t = [a-w-i for i, (a, w) in enumerate(zip(alpha, x))]
    if len(set(t)) != len(t):
        return (), 0
    label = tuple(a+i for i, a in enumerate(sorted(t, reverse=True)))
    sign = (-1)**sum(u < v for r, u in enumerate(t) for v in t[r+1:])
    assert min(label, default=0) >= 0
    return label, sign


def project(tab, a, b):
    weights = defaultdict(int)
    for (x, i, j, k), value in tab.items():
        u, s = straighten(a, x[:len(a)])
        v, t = straighten(b, x[len(a):])
        if s*t:
            weights[u, v, i, j, k] += s*t*value
    assert min(weights.values()) >= 0
    out = defaultdict(int)
    for (u, v, i, j, k), value in weights.items():
        if value:
            out[(), i, j, k] += value*dim(u)*dim(v)/dim(a)/dim(b)
    return out, sum(v > 0 for v in weights.values())


if __name__ == "__main__":
    q = Q(7, 9)
    for l, r, cap in [(3, 0, 6), (2, 1, 6), (2, 2, 5), (1, 3, 5)]:
        y = (1, 2)
        w = (3, 4) if r%2 else (3, 4, 5)
        expected = paired(l+r, y, w, q, cap)
        tab = direct(l+r, y, w, q, cap)
        stats = []
        for step in [0, 1]:
            a, b = [tuple(3*cap-step*i for i in range(v)) for v in (l, r)]
            seen, count = project(tab, a, b)
            assert seen == expected
            stats.append(count)
        print("ranks", l, r, len(y), len(w), "cap", cap, "cost coefficients",
              len(expected), "nonzero labels", *stats, flush=True)
