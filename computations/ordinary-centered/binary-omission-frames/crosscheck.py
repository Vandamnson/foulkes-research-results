"""Modular certificates for squarefree coefficients of ternary brackets."""
from collections import Counter
from functools import cache
from math import prod, isqrt

assert __debug__
MOD = 10007
assert all(MOD % i for i in range(2, isqrt(MOD)+1))


def shapes(s, n, top, floor):
    if not n:
        if not s:
            yield ()
        return
    for x in range(min(top, s-(n-1)*floor), max(floor, (s+n-1)//n)-1, -1):
        for z in shapes(s-x, n-1, x, floor):
            yield (x,)+z


def binary_dimension(d):
    coef = [1]
    for h in d:
        nxt = [0]*(len(coef)+h)
        for i, x in enumerate(coef):
            for j in range(h+1):
                nxt[i+j] += x
        coef = nxt
    p = sum(d)//2
    return coef[p]-coef[p-1]


def brackets(degrees, p):
    """Rows increase weakly and every column is strict."""
    def extend(j, a, b, c):
        if j == len(degrees):
            assert len(a) == len(b) == len(c) == p
            yield tuple(zip(a, b, c))
            return
        h = degrees[j]
        for i in range(min(p-len(a), h)+1):
            for k in range(min(len(a)-len(b), h-i)+1):
                r = h-i-k
                if r <= len(b)-len(c):
                    yield from extend(j+1, a+(j,)*i, b+(j,)*k, c+(j,)*r)
    yield from extend(0, (), (), ())


def coefficients(g, p):
    """Laplace expand along the marked row, taking each mark once."""
    hits = Counter()

    def step(k, used, terms, sign):
        if k == p:
            assert len(used) == p
            hits[tuple(sorted(terms))] += sign
            return
        edge = g[k]
        for j, x in enumerate(edge):
            if x < p and x not in used:
                step(k+1, used | {x}, terms+(edge[:j]+edge[j+1:],), sign*(-1)**j)

    step(0, set(), (), 1)
    return {z: c for z, c in hits.items() if c}


def add(rows, a):
    for i in range(len(a)):
        x = a[i] % MOD
        if not x:
            continue
        if i not in rows:
            r = pow(x, -1, MOD)
            rows[i] = [r*y % MOD for y in a]
            return
        a = [(y-x*z) % MOD for y, z in zip(a, rows[i])]


def points(n, m):
    # The sample points only witness rank. No probabilistic conclusion.
    t = 71
    for _ in range(m):
        r = []
        for _ in range(n):
            t = (1664525*t+1013904223) % (2**32)
            r.append(t % MOD)
        yield r


def rank(p, d):
    m = binary_dimension(d)
    assert m > 0 and sum(d) == 2*p
    q = tuple(x+int(i < p) for i, x in enumerate(d))
    ev = list(points(len(d), m+5))

    @cache
    def values(f):
        return [prod(a[i]-a[j] for i, j in f) % MOD for a in ev]

    pivots = {}
    tested = 0
    for g in brackets(q, p):
        assert all(i < j < k for i, j, k in g)
        assert Counter(x for e in g for x in e) == Counter(dict(enumerate(q)))
        tested += 1
        v = [0]*len(ev)
        for term, c in coefficients(g, p).items():
            v = [y+c*z for y, z in zip(v, values(term))]
        add(pivots, [x % MOD for x in v])
        if len(pivots) == m:
            break
    values.cache_clear()
    return m, len(pivots), tested


def main():
    cases = [(4, (1,)*8), (6, (3,3,3,1,1,0,1))]
    for p in (6, 8):
        cases.extend((p, d) for d in shapes(2*p, p, p-2, int(p == 6))
                     if p != 6 or d.count(1) <= 2)
        cases.append((p, (2,)*(p-1)+(1, 1)))
    cols = pivots = 0
    for p, d in cases:
        m, r, count = rank(p, d)
        assert r == m, (p, d, m, r)
        cols += count
        pivots += r
    print("tableau check", len(cases), "lists", cols, "columns", pivots, "pivots")
    for p in (4, 5, 7):
        print("uniform control", p, rank(p, (2,)*p))
    q = rank(5, (2,)*4+(1,1))
    print("odd mixed control", q)
    assert q[:2] == (9,8)


if __name__ == "__main__":
    main()
