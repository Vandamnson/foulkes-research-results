"""Check all exterior degrees of both orientations in small rank."""
from collections import Counter
from functools import lru_cache
from compare import F, vectors, shifts


@lru_cache(None)
def parts(w):
    if not w:
        return ((),)
    return tuple((i,)+v for i in range(w[0]+1) for v in parts(w[1:]))


def sub(w, u, scale=1):
    return tuple(x-scale*y for x, y in zip(w, u))


def ordered(w):
    return tuple(sorted(w, reverse=True))


@lru_cache(None)
def newton(r, w, threshold, wedge):
    if r == 0:
        return int(not any(w))
    if r*threshold > sum(w):
        return 0
    result = 0
    for j in range(1, r+1):
        sign = -1 if wedge and not j % 2 else 1
        for u in parts(tuple(t//j for t in w)):
            if sum(u) >= threshold:
                result += sign*newton(r-j, ordered(sub(w, u, j)), threshold, wedge)
    assert result >= 0 and result % r == 0
    return result//r


@lru_cache(None)
def weight(m, n, j, w):
    if j > n+1 or sum(w) < j*m + n+1:
        return 0
    value = 0
    for u in parts(w):
        if sum(u) < j*(m+1):
            continue
        t = ordered(u)
        excess = newton(j, t, m+1, True)-newton(j, t, m+2, True)
        if excess:
            value += excess*newton(n+1-j, ordered(sub(w, u)), 1, False)
    return value


def arm(m, n, mu):
    return [sum(s*weight(m, n, j, w) for w, s in shifts(mu))
            if j*m+n+1 <= sum(mu) else 0 for j in range(1, max(m, n)+2)]


def mixed(m, n, mu):
    return F(n+1, m+1, mu) - F(n, m+1, mu) - F(n+1, m, mu) + F(n, m, mu)

def test():
    counts = Counter()
    for size in range(1, 23):
        for mu0 in vectors(3, size, size):
            mu = tuple(i for i in mu0 if i)
            for m in range(2,6):
                for n in range(m+1, min(7,m+3)):
                    x, y = arm(m,n,mu), arm(n,m,mu)
                    for i, j, z in ((m,n,x), (n,m,y)):
                        assert sum((-1)**k*t for k,t in enumerate(z)) == mixed(i,j,mu)
                        counts["full expansions"] += 1
                    for j in range(1,m):
                        r = x[j-1]-y[j-1]
                        assert r >= 0
                        counts["individual comparisons"] += 1
                        counts["positive R"+str(j)] += r > 0
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    test()
