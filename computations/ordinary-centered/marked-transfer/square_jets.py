"""Evaluate the first derivative and projected transfer on a singular square."""
from collections import Counter
from itertools import product
from math import factorial, prod
from spaces import extract
from square import highest, linear_combination, split, reduce_column, raises

assert __debug__


def split_slots(rows):
    # Evaluate a product of vectors on monomials using the ordinary
    # symmetric tensor inclusion (count permutations of repeated letters).
    n,h = len(rows),len(rows[0])
    out = Counter()
    for t in product(range(h), repeat=n):
        w = tuple(t.count(i) for i in range(h))
        out[w] += prod(r[i] for r,i in zip(rows,t))
    return {w:c*prod(map(factorial,w)) for w,c in out.items()}   # n! times value


def gradient(poly,points):
    f = split_slots(points)
    out = Counter()
    assert not sum(c*prod(f[x] for x in m) for m,c in poly.items())
    for m,c in poly.items():
        for i,x in enumerate(m):
            out[x] += c*prod(f[y] for j,y in enumerate(m) if i!=j)
    return {i:v for i,v in out.items() if v}


def run():
    lam = (14,7,2,2)
    size,vs = highest(5,5,lam)
    bank,ker = {},[]
    for i,f in enumerate(vs):
        z = reduce_column(bank,split(f),{i:1})
        if z:
            ker.append(linear_combination(vs,z))
    F, = ker
    assert F and not split(F)
    assert not linear_combination([raises(m) for m in F],dict(enumerate(F.values())))
    rows = [(1,2,3,5),(2,5,-2,3),(1,7,4,11),(4,2,1,-1),(1,1,2,3)]
    grad = gradient(F,rows)
    assert grad
    print("type",lam,"ambient",size,"highest",len(vs),"canonical rank",len(bank))
    print("monomials",len(F),"nonzero first derivatives at fixed product",len(grad))
    print("first derivative",min(grad),grad[min(grad)])
    pieces = {}
    for (u,m),c in extract(F).items():
        pieces.setdefault(u,{})[m] = c
    # Different receiver monomials give distinct residual torus weights.
    # A nonzero derivative on split forms proves a nonzero class in J^1.
    visible = [u for u in pieces if sum(u[2:])]
    seen = [u for u,g in pieces.items() if gradient(g,rows[:4])]
    print("extracted coefficients",len(pieces),"after binary removal",len(visible))
    print("nonzero first jets",len(seen),"after binary removal",len(set(visible)&set(seen)))
    print("visible by transverse degree", sorted(Counter(sum(u[2:]) for u in visible).items()))
    assert set(seen)==set(pieces) and len(visible)>0
    assert all(not split(g) for g in pieces.values())


if __name__=="__main__":
    run()
