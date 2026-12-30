"""Single-column systems in a changed basis and transverse orders at the pivots."""
from math import comb
from random import Random

P = 1000003
rng = Random(114380)


def mul(a, b):
    y = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, z in enumerate(b):
            y[i+j] = (y[i+j]+x*z) % P
    return y


def powers(x, d):
    a = [1]
    for _ in range(d):
        a = mul(a, x)
    return a


def rank(rows):
    pivots = {}
    for r in rows:
        while any(r):
            k = next(i for i, x in enumerate(r) if x)
            c = r[k]
            if k not in pivots:
                pivots[k] = [(x*pow(c, -1, P)) % P for x in r]
                break
            r = [(x-c*y) % P for x, y in zip(r, pivots[k])]
    return len(pivots)


def test(a, b, c, d):
    # x,y form a basis. X,Y are the dual basis scaled by its determinant.
    x, y = (a,b), (c,d)
    X, Y = (d, -c), (-b, a)
    u, v, w = mul(X,X), mul(X,Y), mul(Y,Y)
    squarefree = [u,w]
    generators = [[], [v], [u], [u,mul(v,Y)], squarefree, [v,w], [u,v,w]]
    count = 0
    for n in range(2, 26):
        basis = [mul(powers(x,i), powers(y,n-i)) for i in range(n+1)]
        scale = [pow(comb(n,i), -1, P) for i in range(n+1)]
        clean = [range(n+1), [0,n], [0,1], [0,1] if n == 2 else [0],
                 [1] if n == 2 else [], [n], []]
        for gs, inds in zip(generators, clean):
            rels = []
            for z in gs:
                for i in range(n+2-len(z)):
                    rels.append([0]*i + z + [0]*(n+1-len(z)-i))
            assert rank(rels) == n+1-len(inds)
            for i in inds:
                row = [y*z % P for y,z in zip(basis[i], scale)]
                assert all(sum(u*v for u,v in zip(row,r)) % P == 0 for r in rels)
            count += 1
    return count


def gram(q,r):
    a,b,c = q
    d,e,f = r
    return b*e-2*(a*f+c*d)


def transversal(t, stage):
    x, y = (0,1,0), (t,0,1)
    if stage == 'C':
        return gram(x,x)*gram(y,y)-gram(x,y)**2
    return gram(y,y)


total = 0
for _ in range(16):
    a,b,c,d = [rng.randrange(1, 10000) for i in range(4)]
    assert (a*d-b*c) % P
    total += test(a,b,c,d)
print('rotated single-column checks', total)
for stage in ['C','E']:
    for order in range(1, 31):
        # The restricted pivot equation has degree at most two. The values
        # of its power at 2*order+1 distinct points certify this identity.
        c = transversal(1, stage)
        assert c
        for t in range(2*order+1):
            assert transversal(t, stage)**order == c**order * t**order
    print('stage', stage, 'transverse powers 1 through 30')
