"""Characteristic polynomial filters and chart calculations in Section 5."""
from random import Random

P = 1009
rng = Random(89)


def trim(f):
    f = list(f)
    while f and f[-1] == 0:
        f.pop()
    return f


def mult(f, g):
    h = [0]*(len(f)+len(g))
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            h[i+j] = (h[i+j]+x*y) % P
    return trim(h)


def divide(f, g):
    f = trim(f)
    assert g and g[-1] == 1
    q = [0] * max(0, len(f)-len(g)+1)
    while len(f) >= len(g):
        k = len(f)-len(g)
        q[k] = f[-1]
        for j, x in enumerate(g):
            f[k+j] = (f[k+j] - x*q[k]) % P
        f = trim(f)
    return q, f


def exact(f, g):
    q, r = divide(f, g)
    assert not r
    return q


def monic_gcd(f, h):
    # Reduce the multiples x^i h modulo f. Column reduction in descending
    # degree selects the monic polynomial of smallest degree in this image.
    pivots = {}
    n = len(f)-1
    v = divide(h, f)[1]
    for i in range(n):
        w = v[:]
        while w and len(w) in pivots:
            w = trim([(x-w[-1]*y) % P for x, y in zip(w, pivots[len(w)])])
        if w:
            pivots[len(w)] = [x*pow(w[-1], -1, P) % P for x in w]
        v = divide([0]+v,f)[1]
    d = pivots[min(pivots)] if pivots else f
    assert len(d)-1 == n-len(pivots)
    return d


def poly(roots):
    f = [1]
    for x in roots:
        f = mult(f, [(-x) % P, 1])
    return f


checks = 0
for g in range(3,18):
    for r in range(1,8):
        for _ in range(5):
            roots = rng.sample(range(1,P), g+r)
            chosen = roots[:g]
            old = roots[g:]
            orders = [rng.randint(1,4) for t in old]
            p = poly(chosen + [x for x,m in zip(old,orders) for i in range(m)])
            der = [i*x % P for i, x in enumerate(p)][1:]
            h = monic_gcd(p,der)
            distinct = exact(p,h)
            simple = exact(distinct,monic_gcd(distinct,h))
            extras = [x for x,m in zip(old,orders) if m == 1]
            assert simple == poly(chosen+extras)
            keep = chosen + [x for x in extras if rng.randrange(2)]
            drop = [x for x in keep if x not in chosen and rng.randrange(2)]
            eq = mult(poly(keep), poly([0,0]))
            if len(keep) == g+len(extras) and rng.randrange(2):
                eq = []
            a = monic_gcd(simple,eq)
            final = exact(a,monic_gcd(a,poly(drop)))
            assert final == poly(x for x in keep if x not in drop)
            checks += 1
print('simple-root and vanishing filters', checks)
