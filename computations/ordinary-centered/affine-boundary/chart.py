"""Exact ranks on the affine chart. Wedges are alternating sums, with no divisor."""
from functools import cache
from itertools import product
from math import comb, gcd, prod
from collections import Counter

assert __debug__


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


@cache
def words(bound):
    return tuple(product(*(range(r+1) for r in bound)))


def patterns(n, c, weight, alt, lower=None):
    if not n:
        if not any(weight):
            yield ()
        return
    if sum(weight) > n*c:
        return
    for term in words(weight):
        if sum(term) > c or (lower is not None and term <= lower):
            continue
        for tail in patterns(n-1, c, sub(weight, term), alt, term if alt else None):
            yield (term,)+tail


def canonical(t, alt):
    if not alt:
        return t, 1
    if len(set(t)) != len(t):
        return t, 0
    inversions = sum(x > y for i, x in enumerate(t) for y in t[i+1:])
    return tuple(sorted(t)), (-1)**inversions


def gradient(t, alt):
    col = Counter()
    for i, f in enumerate(t):
        for j, power in enumerate(f):
            if not power:
                continue
            new = f[:j]+(power-1,)+f[j+1:]
            k, sign = canonical(t[:i]+(new,)+t[i+1:], alt)
            col[j, k] += sign*power
    return {k: v for k, v in col.items() if v}


@cache
def translations(t, n):
    # Coefficients at a common translation by a vector with formal coordinates.
    if not t:
        return (((), (), 1),) if n == 0 else ()
    if n > sum(map(sum, t)):
        return ()
    out = []
    for cut in words(t[0]):
        r = sum(cut)
        if r > n:
            continue
        coeff = prod(comb(a, b) for a, b in zip(t[0], cut))
        for s, z, q in translations(t[1:], n-r):
            out.append((add(cut, s) if s else cut, (sub(t[0], cut),)+z, coeff*q))
    return tuple(out)


def receiver(t, c, alt):
    n = len(t)
    col = Counter()
    for i in range(n):
        b = t[:i]+t[i+1:]
        scale = prod(c-sum(v) for v in b)
        if not scale:
            continue
        if alt:
            scale *= (-1)**i
        for s, z, q in translations((t[i],)+b, n):
            tail, sign = canonical(z[1:], alt)
            col[0 if alt else i, s, z[0], tail] += sign*q*scale
    return {k: v for k, v in col.items() if v}


def rank(cols):
    # Sparse elimination over Q using primitive integer vectors.
    piv = {}
    for column in cols:
        v = column.copy()
        while v:
            x = min(v)
            if x not in piv:
                piv[x] = v
                break
            row = piv[x]
            a, b = row[x], v[x]
            w = {k: a*val for k, val in v.items()}
            for k, val in row.items():
                w[k] = w.get(k, 0)-b*val
            common = gcd(*w.values())
            v = {k: val//common for k, val in w.items() if val}
    return len(piv)


def check(n, c, wt, alt):
    cols = list(patterns(n, c, wt, alt))
    assert cols and all(sum(sum(v) == c for v in t) <= 1 for t in cols)
    full = [gradient(t, alt) for t in cols]
    interior = [{k: v for k, v in f.items() if max(map(sum, k[1])) < c} for f in full]
    equations = [{(0, k): v for k, v in f.items()} |
                 {(1, k): v for k, v in receiver(t, c, alt).items()}
                 for t, f in zip(cols, interior)]
    r, r0, r1 = map(rank, (full, interior, equations))
    print("alt" if alt else "labelled", n, c, wt, "columns", len(cols),
          "translation", r, "interior", r0, "with receiver", r1, "lifts", len(cols)-r)
    assert r0 <= r == r1
    translations.cache_clear()


if __name__ == "__main__":
    for n, c, wt in [(4, 4, (3, 3)), (4, 5, (4, 3)), (5, 5, (7,))]:
        check(n, c, wt, False)
    for n, c, wt in [(4, 4, (4, 3)), (4, 4, (3, 2, 2)),
                     (5, 5, (3, 3, 3)), (5, 5, (4, 3, 3)),
                     (5, 6, (4, 3, 3)), (6, 6, (7, 2, 1, 1))]:
        check(n, c, wt, True)
