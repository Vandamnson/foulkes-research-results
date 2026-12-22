"""Compare conditional GL labels to pairing, tracking sites and signed degree."""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from math import comb, prod
from paired import super_value
from strips import principal
assert __debug__


def mul(a, b, cap):
    out = defaultdict(int)
    for (x, i, j, n, u), s in a.items():
        for (y, k, l, m, v), t in b.items():
            if i+j+k+l <= cap:
                out[tuple(p+r for p, r in zip(x, y)), i+k, j+l, n+m, u+v] += s*t
    return out


def direct(g, e, cap, q):
    zero = (0,)*g
    out = {(zero, 0, 0, 0, 0): Q(1)}
    for I in product(range(2), repeat=g):
        for i, j in [(1, 0), (0, 1), (1, 1)]:
            odd = (e+sum(I)+i+j) % 2
            group = {}
            for k in range(cap//(i+j)+1):
                val = principal((1,)*k if odd else (k,), q)
                group[tuple(k*r for r in I), i*k, j*k, k, 0] = val
            out = mul(out, group, cap)
    for i, j in [(1, 0), (0, 1)]:
        for shift in range(2):
            out = mul(out, {(zero, k*i, k*j, 0, k): q**(-shift*k)
                            for k in range(cap+1)}, cap)
        for r in range(g):
            neg = tuple(-int(t == r) for t in range(g))
            out = mul(out, {(zero, 0, 0, 0, 0): 1, (neg, i, j, 0, 1): 1}, cap)
    return out


def paired(g, cap, q):
    out = {((), 0, 0, 0, 0): Q(1)}
    # Wedge^1 has two letters, wedge^2 one letter.
    block = defaultdict(int)
    for k in range(cap+1):
        for b in range(k//2+1):
            for i in range(b, k-b+1):
                block[(), i, k-i, k, 0] += super_value((k-b, b), q)
    square = {((), k, k, k, 0): super_value((k,), q) for k in range(cap//2+1)}
    pair = mul(block, square, cap)
    for _ in range(2**(g-1)):
        out = mul(out, pair, cap)
    for i, j in [(1, 0), (0, 1)]:
        coeff = defaultdict(int)
        for u in range(cap+1):
            for h in range(min(u, g)+1):
                coeff[(), u*i, u*j, 0, u] += comb(g, h)*sum(q**(-d) for d in range(u-h+1))
        out = mul(out, coeff, cap)
    return out


def dim(a):
    return prod(Q(a[i]-a[j]+j-i, j-i) for i in range(len(a)) for j in range(i+1, len(a)))


def labels(table, alpha):
    out = defaultdict(int)
    for (x, i, j, n, u), v in table.items():
        # Extract on rank two Z. Straighten the prescribed shifted GL weight.
        wanted = tuple(a-y-r for r, (a, y) in enumerate(zip(alpha, x)))
        if len(set(wanted)) < len(wanted):
            continue
        sign = (-1)**sum(b > a for r, a in enumerate(wanted) for b in wanted[r+1:])
        label = tuple(a+r for r, a in enumerate(sorted(wanted, reverse=True)))
        assert min(label, default=0) >= 0
        if i >= j:
            out[label, i, j, n, u] += v*sign
        if i-1 >= j+1:
            out[label, i-1, j+1, n, u] -= v*sign
    assert min(out.values()) >= 0
    total = defaultdict(int)
    for (label, i, j, n, u), v in out.items():
        if v:
            total[i, j, n, u] += v*dim(label)/dim(alpha)
    return dict(total), sum(bool(v) for v in out.values())


if __name__ == "__main__":
    for g, cap in [(1, 6), (2, 6), (3, 5), (4, 4)]:
        q = Q(5, 7)
        want, _ = labels(paired(g, cap, q), ())
        for e in range(2):
            raw = direct(g, e, cap, q)
            stats = []
            for alpha in [(cap,)*g, tuple(cap+g-i for i in range(g))]:
                have, n = labels(raw, alpha)
                assert have == want
                stats.append(n)
            print("rank", g, "parity", e, "cap", cap, "coefficients", len(want),
                  "nonzero labels", *stats, flush=True)
