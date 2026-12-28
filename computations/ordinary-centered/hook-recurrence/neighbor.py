"""Check the shorter-gap identities with independent Gaussian polynomials."""
from collections import Counter
from functools import cache


def plus(v, w, scale=1):
    n = max(len(v), len(w))
    if not v or not w:
        return v or tuple(scale*t for t in w)
    assert (len(w)-len(v)) % 2 == 0
    z = [0]*n
    for p, a in [(v, 1), (w, scale)]:
        h = (n-len(p))//2
        for i, t in enumerate(p):
            z[h+i] += a*t
    i = 0
    while i < n and not z[i]:
        i += 1
    return tuple(z[i:n-i])


def times(v, w, *args):
    if not v or not w:
        return ()
    z = [0]*(len(v)+len(w)-1)
    for i, h in enumerate(v):
        for j, t in enumerate(w):
            z[i+j] += h*t
    return times(z, *args) if args else tuple(z)


def U(n):
    return (1,)*n


@cache
def G(m, n):
    if min(m, n) < 0:
        return ()
    if m == 0 or n == 0:
        return (1,)
    a, b = G(m-1, n), G(m, n-1)
    return tuple(x+y for x, y in zip(a+(0,)*n, (0,)*m+b))


def genuine(v):
    return v == v[::-1] and all(v[i] >= (v[i-1] if i else 0)
                                for i in range((len(v)+1)//2))


@cache
def corner(h, w, r):
    assert w >= h >= r >= 1
    return plus(times(G(w, h-r), G(r, w-r-1)),
                times(G(h, w-r), G(r, h-r-1)), -1)


def step(h, w, r):
    assert w > h >= r >= 2
    x, y, k = h-r, w-r, r-1
    return (times(U(x+1), corner(h, w-1, r-1)), times(G(w, x), G(k-1, y)))


def check():
    counts = Counter()
    for h in range(1, 16):
        for w in range(h+1, h+13):
            for r in range(1, h+1):
                x, y, k, n = h-r, w-r, r-1, h+w-r
                c = corner(h, w, r)
                assert times(U(h), c) == times(U(w-h), G(w, x), G(k, y))
                counts["quotients"] += 1
                if r >= 2:
                    a, b = step(h, w, r)
                    assert times(U(k), c) == plus(a, b)
                    if (w-h) % 2:
                        assert genuine(a) and genuine(b)
                    assert genuine(times(U(k), c))
                    counts["leg identities"] += 1
                a = times(U(k+1), corner(h+1, w, r+1))
                b = times(G(h+1, y-1), G(k, x))
                assert times(U(y), c) == plus(a, b)
                a = times(U(n), corner(h, w-1, r))
                b = times(G(w, x), G(y-1, k))
                assert times(U(y), c) == plus(a, b)
                a = times(U(x+1), corner(h+1, w, r))
                b = times(G(h+1, y), G(k, x))
                assert times(U(n+1), c) == plus(a, b)
                assert genuine(times(U(y), c)) and genuine(times(U(n+1), c))
                counts["other identities"] += 3
                if (w-h) % 2 == 0:
                    assert genuine(c)
                    counts["even gaps"] += 1
                if not genuine(c):
                    counts["bare failures at odd gaps"] += 1
    for k, v in sorted(counts.items()):
        print(k, v)
    c = corner(4, 7, 3)
    assert not genuine(c)
    print("bare coefficients (4,7,3)", c)
    print("after multiplying by [2]", times(U(2), c))


if __name__ == "__main__":
    check()
