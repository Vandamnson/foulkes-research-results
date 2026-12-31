"""Exact comparisons of (8) and (9) at ranks two in both trailing alphabets.

Compute the mixed Euler product in ordinary monomials and extract by
the Weyl alternant. Independently enumerate the reduced alphabets.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import permutations, product

LIMIT = 5


def shifts(n):
    for p in permutations(range(n)):
        k = sum(p[i] > p[j] for j in range(n) for i in range(j))
        yield tuple(x-i for i, x in enumerate(p)), (-1)**k


def splits(n):
    for i in range(n+1):
        yield (i, n-i)


def labels():
    for n in range(LIMIT+1):
        for i in range(n//2+1):
            yield n-i, i


def multiply(tab, inc, subtract=False):
    # Multiply by 1 / (1 - monomial) or by (1 - monomial).
    a, b, u, v, y, z = inc
    assert u+v+y+z > 0
    new = defaultdict(int, tab)
    for (A, B, U, V, Y, Z), count in tab.items():
        m = 1
        while U+V+m*(u+v) <= LIMIT and Y+Z+m*(y+z) <= LIMIT:
            new[A+m*a, B+m*b, U+m*u, V+m*v, Y+m*y, Z+m*z] += (
                -count if subtract else count)
            if subtract:
                break
            m += 1
    return {k:v for k,v in new.items() if v}


def direct(h, cap):
    # Exclude the pure leading alphabet of degree h, restoring it below.
    table = {(0,)*6: 1}
    for p in range(h, cap+1):
        for j in range(min(p, LIMIT)+1):
            if p == h and not j:
                continue
            for u,v in splits(j):
                for b in range(p-j+1 if h==2 else 1):
                    for y,z in splits(p-h):
                        table = multiply(table, (p-j-b,b,u,v,y,z))
    for i in ([0,1,2,3] if h==2 else [0,2,3]):
        for y,z in splits(1):
            row = tuple(int(j==i) for j in range(4)) + (y,z)
            table = multiply(table, row, True)
    terms = defaultdict(list)
    for (a,b,u,v,y,z), m in table.items():
        terms[u,v,y,z].append((a,b,m))

    @cache
    def weight(core, u, v, y, z):
        total = 0
        for a,b,m in terms.get((u,v,y,z), ()):
            A = core[0]-a
            if h == 1:
                if A >= 0:
                    total += m
            else:
                B = core[1]-b
                if min(A,B)>=0 and (A-B)%2 == 0:
                    # Solutions of 2i+j=A, j+2l=B in nonnegative integers.
                    total += m * (min(A,B)//2 + 1)
        return total

    signed = list(shifts(h+2))

    def coefficient(core, u, v, y, z):
        total = 0
        for s, sign in signed:
            x = tuple(i+j for i,j in zip(core,s))
            U, V = u+s[-2], v+s[-1]
            total += sign*(weight(x,U,V,y,z)-weight(x,U,V,y+1,z-1))
        return total
    return coefficient


def reduced(h, cap):
    if h == 1:
        modes = [(2,2,0)]
        for p in range(3,cap+1):
            modes.extend((p,j,0) for j in range(p+1))
    else:
        modes = [(2,2,0)] + [(3,j,3-j) for j in range(4)]
        for p in range(4,cap+1):
            modes.extend((p,j,t) for j in range(p+1)
                         for t in range(p-j,-1,-2))
    powers = {(0,)*6: 1}
    reflection = {(0,)*6: 1}
    for p,j,t in modes:
        for u,v in splits(j):
            for y,z in splits(p-h):
                powers = multiply(powers, (t,0,u,v,y,z))
                if h == 2:
                    if t:
                        powers = multiply(powers, (-t,0,u,v,y,z))
                    # A reflection-fixed monomial uses both weights equally.
                    k = 2 if t else 1
                    reflection = multiply(reflection,(0,0,k*u,k*v,k*y,k*z))

    @cache
    def weight(t,u,v,y,z):
        if h == 1:
            return powers.get((0,0,u,v,y,z),0)
        fixed = 0 if t%2 else reflection.get((0,0,u,v,y,z),0)
        zero = sum(powers.get((i,0,u,v,y,z),0) for i in range(-t,t+1,2))
        assert (fixed+zero)%2 == 0
        return (fixed+zero)//2

    def coefficient(t,u,v,y,z):
        return (weight(t,u,v,y,z) - weight(t,u+1,v-1,y,z)
                - weight(t,u,v,y+1,z-1) + weight(t,u+1,v-1,y+1,z-1))
    return coefficient


def check(h, caps):
    complete = Counter()
    outside = None
    for cap in caps:
        left = direct(h,cap)
        right = reduced(h,cap)
        counts = Counter()
        for (u,v),(y,z) in product(labels(),repeat=2):
            U = y+z
            for t in range(1 if h==1 else 9):
                expected = right(t,u,v,y,z)
                assert expected >= 0
                for c in (range(1,14) if h==1 else range(2,32,2)):
                    core = (c,) if h==1 else (c,c-t)
                    l, rem = divmod(sum(core)+u+v-U,h)
                    if core[-1]<u or rem or l<1:
                        continue
                    actual = left(core,u,v,y,z)
                    need = 2*U if h==1 else t+u+2*U+y
                    if c<need:
                        if actual!=expected and outside is None:
                            outside = (cap,c,t,(u,v),(y,z),actual,expected)
                        continue
                    assert actual==expected, (cap,c,t,u,v,y,z,actual,expected)
                    counts["tests"] += 1
                    counts["nonzero"] += int(expected>0)
                    if h==2 and t+u+v+3*U>c:
                        counts["added"] += 1
                        counts["added nonzero"] += int(expected>0)
                        if v and z:
                            counts["both tails"] += 1
        print("floor", h, "cap", cap, dict(sorted(counts.items())))
        complete.update(counts)
    assert complete["nonzero"] and outside is not None
    if h==2:
        assert complete["added nonzero"] and complete["both tails"]
    print("floor", h, "total", dict(sorted(complete.items())))
    print("outside cutoff (cap,c,t,nu,eta,direct,reduced)",outside)


if __name__ == "__main__":
    check(1,range(3,7))
    check(2,range(3,8))
