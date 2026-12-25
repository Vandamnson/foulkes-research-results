"""Test the pair cone by direct vertical Pieri, including ties and nontrivial rounding."""
from fractions import Fraction
from itertools import combinations
from random import Random

rng = Random(621009)
count = 0


def parts(n, k, h):
    if not k:
        if not n:
            yield ()
        return
    for j in range(min(n, h), (n-1)//k, -1):
        for nu in parts(n-j, k-1, j):
            yield (j,)+nu


def subtract(gamma):
    a = list(gamma)
    while sum(a):
        assert sum(a) % 2 == 0
        i, j = sorted(range(len(a)), key=lambda x: (a[x], x), reverse=True)[:2]
        a[i] -= 1
        a[j] -= 1
        assert a == sorted(a, reverse=True) and min(a) >= 0
        assert a[0]*2 <= sum(a)


def split(gamma, w):
    k = len(gamma)
    c = [gamma[j]-gamma[j+1] for j in range(k-1)]+[gamma[-1]]
    rem = c[0]
    weights = []
    for j in range(2, k+1):
        m = min(rem, (j-2)*c[j-1])
        rem -= m
        special = Fraction(m, j-2) if j > 2 else 0
        for v, size in [(special, j-1), (c[j-1]-special, 1)]:
            weights.append((v, (size,)+(1,)*(j-1)+(0,)*(k-j)))
    assert not rem
    mu = []
    for i in range(k):
        assert sum(v*shape[i] for v, shape in weights) == gamma[i]
        mu.append(gamma[i]-sum((v//(2*w))*2*w*shape[i] for v, shape in weights))
    assert mu == sorted(mu, reverse=True) and min(mu) >= 0
    assert sum(mu) <= 8*k*k*w


for k in range(3, 9):
    reached = {(0,)*k}
    for n in range(1, 12):
        nxt = set()
        for lam in reached:
            for i, j in combinations(range(k), 2):
                v = list(lam)
                v[i] += 1
                v[j] += 1
                if v == sorted(v, reverse=True):
                    nxt.add(tuple(v))
        reached = nxt
        full = set(parts(2*n, k, 2*n))
        expected = {v for v in full if v[0] <= n}
        assert expected == reached
        for shape in reached:
            subtract(shape)
            split(shape, 1)
            count += 1
    print("k", k, "pairs", n, "reachable", len(reached), "partitions", len(full))
print(count, "reachable partitions checked by subtraction and cone splitting")


def stress(k):
    m = k*(k-1)//2
    tests = 0
    for _ in range(100):
        g = tuple(sorted([rng.randrange(1, 10**25) for j in range(k)], reverse=True))
        if 2*g[0] >= sum(g):
            continue
        R = min(g[-1], (sum(g)-2*g[0])//(k-2))//2
        split(tuple(x-R for x in g), rng.randrange(1, 10**11))
        t = rng.randrange(10**30)
        zeta = sorted([rng.randrange(10**10) for i in range(k)], reverse=True)
        zeta[0] += (-sum(zeta)-2*t) % k
        n = sum(zeta)
        degree = n+m+(-t-n-m) % m
        needed = (k*zeta[0]-n+k-3)//(k-2)
        degree += m*max(0, (needed-degree+m-1)//m)
        v, rem = divmod(2*degree-n, k)
        assert (t+degree) % m == rem == 0 and v >= 0
        assert zeta[0]+v <= degree <= 3*n+3*m
        assert sum(x+v for x in zeta) == 2*degree
        tests += 1
    return tests


print(sum(stress(k) for k in range(3, 21)), "large interiors and row lifts")
