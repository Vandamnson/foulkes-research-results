"""Exact order filtration, with a direct check using the Weyl alternant.

Requires Python 3.10 or later. Neither elimination nor the Schur character
check uses modular arithmetic.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import product, permutations
from math import gcd


@cache
def vectors(weight):
    return tuple(v for v in product(*(range(x+1) for x in weight)) if any(v))


def lists(weight, lower=()):
    if not any(weight):
        yield ()
        return
    for v in vectors(weight):
        if v >= lower:
            rest = tuple(x-y for x, y in zip(weight, v))
            for p in lists(rest, v):
                yield (v,)+p


@cache
def distinct(args, cap):
    """The distinct-site sum in centered power sums, with a local cap."""
    if not args:
        return {(): 1}
    v = args[-1]
    out = defaultdict(int)
    if sum(v) > cap:
        return {}
    if sum(v) >= 2:
        for k, c in distinct(args[:-1], cap).items():
            out[tuple(sorted(k+(v,)))] += c
    for i, x in enumerate(args[:-1]):
        y = tuple(a+b for a, b in zip(x, v))
        if sum(y) <= cap:
            merged = tuple(sorted(args[:i]+(y,)+args[i+1:-1]))
            for k, c in distinct(merged, cap).items():
                out[k] -= c
    return {k: c for k, c in out.items() if c}


def leading(v):
    k = min(map(len, v))
    return {p: x for p, x in v.items() if len(p) == k}


def reduce_row(v, pivots):
    while v:
        j = min(v, key=lambda p: (len(p), p))
        if j not in pivots:
            return j, v
        w = pivots[j]
        r, s = w[j], v[j]
        c = gcd(r, s)
        u = {i: x*(r//c) for i, x in v.items()}
        for i, x in w.items():
            u[i] = u.get(i, 0)-x*(s//c)
        g = gcd(*u.values())
        v = {i: x//g for i, x in u.items() if x}
    return None, {}


def initial(rows):
    pivots = {}
    for v in rows:
        j, w = reduce_row(v, pivots)
        if w:
            pivots[j] = w
    return {j: leading(w) for j, w in pivots.items()}


def profile(items):
    return Counter(len(p) for p in items)


def small(p, a):
    return all(sum(x) <= a for x in p)


@cache
def layers(a, b, wt):
    if min(wt) < 0:
        return (Counter(),)*4
    words = list(lists(wt))
    monomials = [p for p in words if all(2 <= sum(x) <= b for x in p)]
    high = [{p: 1} for p in monomials if not small(p, a)]
    source = [distinct(p,b) for p in words if len(p)>a and small(p,b)]
    square = [distinct(p,b) for p in words if len(p)>b and small(p,b)]
    U = initial(source)
    B = initial(square)
    T = initial(square+high)
    L = initial(list(B.values())+high)
    assert all(not reduce_row(v,U)[1] and not reduce_row(v,T)[1] for v in L.values())
    S = profile(monomials)-profile(U)
    Y = profile(monomials)-profile(T)
    E = profile(U)-profile(L)
    G = profile(T)-profile(L)
    assert Y+G == S+E and not any(G[k] for k in range(3))
    # Formula (4) tested by projection to the common low generators.
    def intersection(rows):
        mods = [{p: x for p,x in v.items() if small(p,a)} for v in rows]
        return len(B)-len(initial(mods))
    assert sum(G.values()) == intersection(B.values())-intersection(square)
    return S, Y, E, G


def weyl(wt):
    for p in permutations(range(len(wt))):
        inv = sum(x>y for i, x in enumerate(p) for y in p[i+1:])
        yield (-1)**inv, tuple(x-i+p[i] for i,x in enumerate(wt))


@cache
def weight_count(n, m, tail):
    if min(tail)<0:
        return 0
    return sum(1 for p in lists(tail) if len(p)<=n and small(p,m))


def ordinary(n, m, rho):
    # Restore the initial letter and work on the full, uncentered plethysm.
    lam = (n*m-sum(rho),)+rho
    if lam[0] < lam[1]:
        return 0
    return sum(e*weight_count(n,m,w[1:]) for e,w in weyl(lam) if min(w)>=0)


def schur(a,b,rho):
    cols = [Counter() for _ in range(4)]
    for e,w in weyl(rho):
        for v,z in zip(cols,layers(a,b,tuple(sorted(w,reverse=True)))):
            for k,c in z.items():
                v[k] += e*c
    assert all(c>=0 for v in cols for c in v.values())
    S,Y,E,G = cols
    h = sum(r>0 for r in rho)
    assert all(k>h for k,v in G.items() if v)
    assert sum(S.values()) == ordinary(a,b,rho)
    assert sum(Y.values()) == ordinary(b,a,rho)
    assert Y+G == S+E
    if sum(rho)<=b+2:
        assert all(S[k]<=Y[k] for k in S)
    return [dict(sorted((k,c) for k,c in v.items() if c)) for v in cols]


def shapes(d, h, top):
    if not h:
        if not d:
            yield ()
        return
    for x in range(min(d,top),-1,-1):
        for t in shapes(d-x,h-1,x):
            yield (x,)+t


def run():
    print('a b rows max-degree types positive-source types-with-G')
    for a,b,h,limit in [(3,5,2,9),(4,5,3,9),(4,6,3,9),(5,6,2,10)]:
        counts = [0,0,0]
        for d in range(1,limit+1):
            for rho in shapes(d,h,d):
                S,Y,E,G = schur(a,b,rho)
                counts[0] += 1
                counts[1] += int(bool(S))
                counts[2] += int(bool(G))
        print(a,b,h,limit,*counts,flush=True)
    print('order multiplicities for source, target, E and G')
    for a,b,rho in [(3,5,(5,2)),(3,8,(8,2)),(4,7,(7,2)),(5,9,(9,2)),
                    (4,5,(6,2)),(4,5,(5,3,1))]:
        S,Y,E,G = schur(a,b,rho)
        print(a,b,rho,S,Y,E,G,flush=True)
        if rho==(b,2) and (b+1)%a==0:
            k = (b+1)//a+1
            assert G=={k:1} and E.get(k,0)>=1


if __name__=='__main__':
    run()
