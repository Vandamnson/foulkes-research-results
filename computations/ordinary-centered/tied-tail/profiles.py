"""Check exactness of the two shifted rows and their minor relations over a prime."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb

P = 1000003


@lru_cache(None)
def powers(d, n):
    if d < 0:
        return ()
    if n == 1:
        return ((d,),)
    return tuple((i,)+v for i in range(d+1) for v in powers(d-i, n-1))


def inc(t, i, delta=1):
    v = list(t)
    v[i] += delta
    return tuple(v)


def rank(columns):
    pivots = {}
    for column in columns:
        c = {k: a % P for k, a in column.items() if a % P}
        while c:
            i = max(c)
            if i not in pivots:
                z = pow(c[i], -1, P)
                pivots[i] = {k: a*z % P for k, a in c.items()}
                break
            z = c[i]
            for k, a in pivots[i].items():
                q = (c.get(k, 0) - z*a) % P
                if q:
                    c[k] = q
                else:
                    c.pop(k, None)
    return len(pivots)


def differential(f, t, p):
    for x in powers(f+p, 3):
        for y in powers(t-p, 4):
            for w in combinations((0, 1), p):
                col = defaultdict(int)
                for l in (0, 1):
                    if l in w:
                        continue
                    u = tuple(sorted(w+(l,)))
                    for i, m in enumerate(y):
                        if m and 0 <= i-l < 3:
                            key = (inc(x, i-l), inc(y, i, -1), u)
                            col[key] += (-1 if w and w[0] < l else 1)*m
                yield col


def minors(f):
    for x in powers(f-2, 3):
        for triple in combinations(range(4), 3):
            col = defaultdict(int)
            for i in triple:
                a, b = [u for u in triple if u != i]
                for u, v, sgn in ((a, b, 1), (b, a, -1)):
                    if u <= 2 and v >= 1:
                        col[inc(inc(x, u), v-1), i] += (-1)**triple.index(i)*sgn
            yield col


def check():
    assert all(P % i for i in range(2, 1001))
    for t in range(1, 9):
        f = 2*t-1
        dim = 2*comb(f+3, 2)*comb(t+2, 3)
        u, v = [rank(differential(f, t, i)) for i in (0, 1)]
        assert u+v == dim
        print("f,t,first rank,second rank,middle dimension", f, t, u, v, dim, flush=True)
    for f in range(21):
        assert rank(minors(f))+rank(differential(f, 1, 0)) == 4*comb(f+2, 2)
    print("minor relations through doubleton degree 20")


if __name__ == "__main__":
    check()
