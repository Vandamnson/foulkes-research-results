"""Check injectivity on entire multihomogeneous pieces and one failure.
Run with CPython 3.10 or later. The rank of an evaluation matrix modulo a
prime is a lower bound for its rank in characteristic zero.
"""
from itertools import combinations, product
from random import Random
from math import prod

P = 1000003


def comps(n, m):
    if m == 1:
        yield (n,)
    else:
        for k in range(n + 1):
            for v in comps(n - k, m - 1):
                yield (k,) + v


def monomials(n, ell, h, weight):
    for size in range(1, ell + 1):
        for degrees in product(*(list(comps(c, size)) for c in weight)):
            if min(map(sum, zip(*degrees))) < h:
                continue
            for sites in combinations(range(n), size):
                yield tuple((i, j, deg[k]) for k, i in enumerate(sites)
                            for j, deg in enumerate(degrees) if deg[k])


def kernel(n, t):
    # D consists of rows of powers 0,...,t-1 at nodes 0,...,n-1.
    # Interpolation in degree <= n-2 shows D V=0 identically.
    V = [[pow(i, k, P) * pow(prod(i - j for j in range(n) if i != j), -1, P) % P
          for k in range(n-t)] for i in range(n)]
    assert all(sum(i**a * V[i][k] for i in range(n)) % P == 0
               for a in range(t) for k in range(n-t))
    return V


def rank(n, t, ell, h, weight, repeated=False):
    V = kernel(n, t)
    mons = list(monomials(n, ell, h, weight))
    if repeated:
        def multiplicity(mon):
            degree = [0]*n
            for i,j,e in mon:
                degree[i] += e
            return degree.count(max(degree))
        mons = [mon for mon in mons if multiplicity(mon)>=t*len(weight)+1]
    rng = Random(12987)
    basis = {}
    for _ in range(len(mons) + 7):
        A = [[rng.randrange(P) for _ in range(n-t)] for _ in weight]
        y = [[sum(x*z for x, z in zip(a, v)) % P for a in A] for v in V]
        row = [prod(pow(y[i][j], e, P) for i, j, e in mon) % P for mon in mons]
        for k in range(len(mons)):
            c = row[k]
            if c:
                if k not in basis:
                    a = pow(c, -1, P)
                    basis[k] = [a*x % P for x in row]
                    break
                row = [(x-c*z) % P for x, z in zip(row, basis[k])]
        if len(basis) == len(mons):
            break
    return len(basis), len(mons)


if __name__ == '__main__':
    assert __debug__
    print('n t ell h weight | rank columns | applicable lemmas')
    for n,t,ell,h,w in [
        (3,1,2,2,(4,)), (5,1,2,2,(6,)), (7,2,2,2,(7,)),
        (9,2,3,2,(6,)), (7,1,3,2,(3,3)), (7,2,2,2,(2,2)),
        (7,2,3,4,(12,)), (6,1,3,3,(9,)), (8,3,2,3,(6,)),
    ]:
        a = n >= 2*t + 2*ell - 1
        b = n >= ell+t+max(t, (ell*t+h-2)//(h-1))
        k, m = rank(n,t,ell,h,w)
        print(n,t,ell,h,w,'|',k,m,'|','1' if a else '-', '2' if b else '-')
        if a or b:
            assert k == m
        else:
            assert (n,t,k,m) == (3,1,5,6)

