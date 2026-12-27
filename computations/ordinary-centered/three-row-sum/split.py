"""Direct expansion of the split maps, and tests after setting [X] to zero."""
from itertools import product, combinations_with_replacement
from collections import Counter, defaultdict
from functools import cache
from math import comb, prod

assert __debug__
x = (1, 0, 0)
A = (2, 0, 0)


def units(d):
    return [(a, b, d-a-b) for a in range(d+1) for b in range(d-a+1)]


def add(v, t):
    return (v[0]+t,) + v[1:]


def mon(*factors):
    return tuple(sorted(factors))


def clean(w):
    return {p: v for p, v in w.items() if v}


@cache
def split(f, s):
    # 2^(d-1) times the symmetric difference operator on one bracket.
    d = sum(f)
    out = Counter()
    for g in product(*(range(k+1) for k in f)):
        h = tuple(a-b for a, b in zip(f, g))
        coeff = (2**(d-1) if not all((sum(g), sum(h))) else 0)
        coeff -= prod(comb(a, b) for a, b in zip(f, g))
        for k in range(s+1):
            u, v = add(g, k), add(h, s-k)
            if sum(u) and sum(v):
                out[mon(u, v)] += coeff * comb(s, k) * (-1)**k
    return clean(out)


def act(p, s):
    result = Counter()
    for i, f in enumerate(p):
        for q, c in split(f, s).items():
            if x not in q:
                result[mon(*p[:i], *q, *p[i+1:])] += c
    return clean(result)


def diff(w, a, b=None):
    out = Counter()
    for p, t in w.items():
        for i, f in enumerate(p):
            g = tuple(k+(j == b)-(j == a) for j, k in enumerate(f))
            if f[a] and sum(g):
                out[mon(*p[:i], g, *p[i+1:])] += t*f[a]
    return clean(out)


def rank(rows):
    # Fraction-free elimination.
    from math import gcd
    pivots = {}
    for w in rows:
        w = dict(w)
        while w:
            p = max(w)
            if p not in pivots:
                pivots[p] = w
                break
            h = pivots[p]
            c = gcd(h[p], w[p])
            r, t = h[p]//c, w[p]//c
            z = Counter({q: n*r for q, n in w.items()})
            z.subtract({q: n*t for q, n in h.items()})
            w = clean(z)
    return len(pivots)


def check():
    diag, commutators = 0, 0
    for s in (2, 4):
        for d in range(1, 13):
            for f in units(d):
                raw = split(f, s)
                for a, b in ((0, None), (1, None), (2, None), (1, 0), (2, 1)):
                    lhs = diff(raw, a, b)
                    rhs = Counter()
                    for (g,), n in diff({(f,): 1}, a, b).items():
                        for p, v in split(g, s).items():
                            rhs[p] += n*v*(2 if b is None else 1)
                    assert lhs == clean(rhs)
                    commutators += 1
                if d == 1:
                    assert not raw
                    continue
                u = f[0]
                if s == 2 and d == 2:
                    expected = 2*(3 if u else 1)
                else:
                    expected = 2*((2**(d-1)-1)*comb(s, 2)
                                  +s*u-comb(u, 2)+(u == d == 2)*2**(d-1))
                assert raw[mon(A, add(f, s-2))] == expected > 0
                for p in raw:
                    l, h = sorted(p, key=sum)
                    if sum(l) == 2 and l != A and sum(h) > 2:
                        assert h[0] > u+s-2
                diag += 1
    print('checked generator commutators', commutators, 'diagonal coefficients', diag)
    for d, r in ((3, 3), (5, 2), (7, 1)):
        terms = [v for k in range(1, d+1) for v in units(k) if v != x]
        cols = [p for p in combinations_with_replacement(terms, r)
                if any(sum(f) > 1 for f in p)]
        for s in (2, 4):
            rk = rank(act(p, s) for p in cols)
            print('cap', d, 'sites', r, 'split', s, 'rank', rk, 'of', len(cols))
            assert rk == len(cols)
    for s in (2, 4):
        # A linear bracket alone is an actual exception.
        assert not act(((0, 1, 0),), s)
    print('both maps kill purely linear products')


if __name__ == '__main__':
    check()
