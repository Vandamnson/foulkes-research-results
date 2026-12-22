"""Compare simultaneous boundary extraction to the full transposed series."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
from sys import path
path.insert(0, str(Path(__file__).resolve().parents[1]/"deficit-strips"))
from levels import alternant, series
assert __debug__


def dominant(w):
    t = tuple(x-i for i, x in enumerate(w))
    if len(t) != len(set(t)):
        return None, 0
    sign = (-1)**sum(y > x for i, x in enumerate(t) for y in t[i+1:])
    p = tuple(a+i for i, a in enumerate(sorted(t, reverse=True)))
    return p, sign if p[-1] >= 0 else 0


def extract(n, f, l, g, h, end):
    d = len(h)
    alpha = h[l:l+g]
    beta = tuple(n-2-i for i in reversed(h[:l]))
    tau = h[l+g:]
    t, s = sum(beta), sum(tau)
    assert t+s < n
    Y, Z = range(g, g+l), range(g+l, d)
    # All boundary scalars by direct level insertion. Record the number of
    # sites separately from the parity of the signed degree.
    table = {((0,)*d, 0, 0, 0): 1}

    def add(v, shift, repeat, external):
        nonlocal table
        out = Counter()
        a, b = sum(v[g:g+l]), sum(v[g+l:])
        for (w, j, k, parity), coef in table.items():
            m = min((t-sum(w[g:g+l]))//a if a else t+s,
                    (s-sum(w[g+l:]))//b if b else t+s)
            for r in range(1+(m if repeat else min(m, 1))):
                key = tuple(x+r*y for x, y in zip(w, v))
                out[key, j+shift*r, k+r*(1-external), (parity+external*r)%2] += coef
        table = out

    for v in product(range(2), repeat=d):
        a, b = sum(v[g:g+l]), sum(v[g+l:])
        if a+b and a <= t and b <= s:
            for i in range(f-l+1+2*a-sum(v)):
                add(v, i, (l+sum(v))%2 == 0, 0)
    basis = [tuple(int(i == j) for i in range(d)) for j in range(d)]
    for i in range(g, d):
        for shift in [0, 1 if i in Y else -1]:
            add(basis[i], shift, True, 1)
        for j in range(g):
            add(tuple(a+(1 if i in Y else -1)*b for a, b in zip(basis[i], basis[j])),
                0, False, 1)
    for i, j in product(Y, Z):
        add(tuple(a+b for a, b in zip(basis[i], basis[j])), 0, False, 1)
    want = {tuple(x+y for x, y in zip(beta+tau, a+b)): r1*r2
            for (a, r1), (b, r2) in product(alternant(l), alternant(len(tau)))}
    projected = Counter()
    for (w, j, k, parity), coef in table.items():
        if w[g:] in want:
            label, mult = dominant(tuple(x-y for x, y in zip(alpha, w[:g])))
            if mult:
                projected[label, j, k, parity] += coef*want[w[g:]]*mult
    assert min(projected.values()) >= 0
    terms = [(key, value) for key, value in projected.items() if value]
    @cache
    def fixed(k):
        return series(n-k, f, l, g, 0, end+sum(alpha)+2*s)
    full = series(n, f, l, d-l, l, end-l+sum(h[l:]))
    values = []
    for B in range(d, end+1):
        val = sum((-1)**e*coef*fixed(k)(label, (), B-j)
                  for (label, j, k, e), coef in terms if B-j-l+sum(label) >= 0)
        assert val == full(h[l:], beta, B)
        values.append(val)
    return values, len(terms), sum(k[-1] for k, m in terms)


if __name__ == "__main__":
    for a, l, g, h in [(9, 1, 3, (6, 4, 3, 3, 1)), (9, 2, 3, (7, 7, 3, 3, 3, 1)),
                       (10, 2, 2, (8, 7, 4, 3, 1)), (10, 3, 1, (8, 8, 8, 4, 1)),
                       (9, 1, 2, (6, 3, 3, 1, 1)), (9, 0, 3, (5, 5, 5, 2, 1))]:
        b = a+1
        end = min(25, (a*b-sum(h))//2)
        old, u, i = extract(a, b, l, g, h, end)
        new, v, j = extract(b, a, l, g, h, end)
        assert all(y >= x >= 0 for x, y in zip(old, new))
        print("a l g heights", a, l, g, h, "per side", len(new), "terms", u+v,
              "odd degree", i+j, "at", end, "S T", old[-1], new[-1], flush=True)
