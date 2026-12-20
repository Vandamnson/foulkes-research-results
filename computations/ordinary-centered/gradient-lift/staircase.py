"""Check a single exchange on labeled slots and on both Foulkes products."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations
from pathlib import Path
import sys
from gradient import local, basis
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"exterior-transfer"))
from reverse import powers, cuts, add, sub, inverse, weight


def words(ds, wt):
    if len(ds) == 1:
        if min(wt) >= 0 and sum(wt) == ds[0]:
            yield (wt,)
        return
    for p in powers(len(wt), ds[0]):
        rem = sub(wt, p)
        if min(rem) >= 0:
            for q in words(ds[1:], rem):
                yield (p,) + q


def balanced(d, h):
    return tuple((d+h-1-i)//h for i in range(h))


def rank(cols):
    # Only lower bounds are needed. A direct transfer calculation gives
    # zero on the predicted kernel and the transfer is injective.
    p = 10009
    assert all(p % i for i in range(2, 101))
    pivots = {}
    for column in cols:
        v = {k: x % p for k, x in column.items() if x % p}
        while v:
            t = min(v)
            if t not in pivots:
                pivots[t] = {k: x*pow(v[t], -1, p) % p for k, x in v.items()}
                break
            r = v[t]
            for k, x in pivots[t].items():
                v[k] = (v.get(k, 0)-r*x) % p
                if not v[k]:
                    del v[k]
    return len(pivots)


def accumulate(dst, v, r):
    for i, x in v.items():
        dst[i] += r*x


@lru_cache(None)
def split_inverse(u, tail):
    # The tail ends with slot i = len(tail)+1. Recover one more letter
    # there using the two-slot formula scaled by a common denominator.
    if not tail:
        assert sum(u) == 1
        return {(u.index(1), ()): 1}
    ans = Counter()
    for v, w, n in cuts(tail[-1])[len(tail)]:
        for (p, q), r in inverse(u, v).items():
            for (letter, rest), x in split_inverse(q, tail[:-1]).items():
                ans[letter, rest+((p, w),)] += x*n*r
    return {k: v for k, v in ans.items() if v}


@lru_cache(None)
def exchange(u, donors):
    # Antisymmetrize the final recovered letter with one letter in slot one.
    ans = Counter()
    for (i, rest), n in split_inverse(u, donors[1:]).items():
        for e in powers(len(u), 1):
            j = e.index(1)
            if i != j and donors[0][j]:
                key = min(i, j), max(i, j), sub(donors[0], e), rest
                ans[key] += n*donors[0][j]*(1 if i < j else -1)
    return {k: v for k, v in ans.items() if v}


def extract(donors):
    # One application of the actual product of directional derivatives.
    z = {((0,)*len(donors[0]), ()): 1}
    for v in donors:
        nxt = Counter()
        for e in powers(len(v), 1):
            n = v[e.index(1)]
            if n:
                for (u, rest), r in z.items():
                    nxt[add(u, e), rest+(sub(v, e),)] += n*r
        z = nxt
    return z


def labeled(t, h):
    k = len(t)
    wt = balanced(sum(t)+k, h)
    g = list(words((k,)+t, wt))
    F = list(words(tuple(d+1 for d in t), wt))
    r = rank(exchange(v[0], v[1:]) for v in g)
    for f in F:
        ans = Counter()
        for (u, T), n in extract(f).items():
            accumulate(ans, exchange(u, T), n)
        assert not any(ans.values())
    assert r == len(g)-len(F)
    print("labeled", t, "weight", wt, "ambient", len(g), "exchange rank", r, "lift", len(F))


def sym(ds, m, h):
    return combinations_with_replacement(powers(h, ds), m)


def comparison(a, d, h):
    b = a+d
    wt = balanced(a*b, h)
    y = list(sym(a, d, h))
    G = list(sym(a, a, h))
    indices = [(p, g) for p in y for g in G if add(weight(p), weight(g)) == wt]
    # Orbit sums in each factor. Keep one specified multiplier and donor.
    @lru_cache(None)
    def on_square(u, g):
        ans = Counter()
        for ordering in set(permutations(g)):
            accumulate(ans, exchange(u, ordering), 1)
        return {k: v for k, v in ans.items() if v}

    def first(p, g):
        col = {}
        for u in set(p):
            i = p.index(u)
            rest = p[:i]+p[i+1:]
            for key, n in on_square(u, g).items():
                col[rest, key] = n
        return col

    def second(p, g):
        col = Counter()
        for u in set(p):
            i = p.index(u)
            for v in set(g):
                if u == v:
                    continue
                j = g.index(v)
                key = p[:i]+p[i+1:], g[:j]+g[j+1:], min(u, v), max(u, v)
                col[key] += 1 if u < v else -1
        return col

    X = sum(weight(t) == wt for t in sym(b, a, h))
    Y = sum(weight(t) == wt for t in sym(a, b, h))
    rx = rank(first(p, g) for p, g in indices)
    ry = rank(second(p, g) for p, g in indices)
    assert rx+X == ry+Y == len(indices)
    print("ordinary", (a,b), "weight", wt, "ambient", len(indices),
          "ranks", (rx,ry), "multiplicities of weight", (X,Y))


def witness():
    c = (2, 2, 3, 4)
    v, _ = local(c, 3)
    t = (4, 1, 1, 2, 3)
    out = Counter()
    for x, e in zip(v, basis(t, 3)):
        if x:
            mon = tuple((d-y, y) for d, y in zip(t, e))
            accumulate(out, exchange(mon[0], mon[1:]), x)
    assert any(out.values())
    print("nonzero exchange on the local solution", sum(bool(x) for x in out.values()))


if __name__ == "__main__":
    for t, h in (((1, 1), 4), ((1, 1, 2), 4), ((1, 1, 2, 3), 3),
                 ((2, 2, 2), 3), ((3, 3, 3, 3), 2), ((3, 3, 3), 3),
                 ((2, 3, 3, 4), 2), ((1, 1, 2, 3, 4), 2)):
        labeled(t, h)
    witness()
    for args in ((2, 1, 3), (2, 3, 3), (3, 1, 3), (3, 2, 3),
                 (3, 3, 2), (4, 1, 2), (4, 2, 2)):
        comparison(*args)
