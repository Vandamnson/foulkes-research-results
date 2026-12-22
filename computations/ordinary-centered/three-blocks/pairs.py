"""Disjoint root ranks in the scalar mixed model at N=3*j.

Set z_i=x_i*y_i, with sum z_i = 0.  In degrees c <= N the products p_mu
of power sums with no part 1 are a basis of symmetric classes. For a
matching, remove the common x_i*y_l factors of the derivatives. The
remaining operation on z is a product of disjoint difference derivatives.
Permutation symmetry makes one fixed matching sufficient.
"""
from random import Random

assert __debug__
P = 1000003
assert all(P % i for i in range(2,1001))
rng = Random(22)


def profiles(c, lo=2):
    if c == 0:
        yield ()
    for h in range(lo, c+1):
        for rest in profiles(c-h, h):
            yield (h,)+rest


def row(n, j, c, basis):
    vals = [rng.randrange(P) for _ in range(n-1)]
    vals.append(-sum(vals) % P)
    table = {}
    for h in range(2,c+1):
        p = sum(pow(t,h,P) for t in vals) % P
        grad = [h*(pow(vals[2*i+1],h-1,P)-pow(vals[2*i],h-1,P)) % P
                for i in range(j)]
        table[h] = p,grad
    out = []
    for mu in basis:
        tab = {0:1}
        for h in mu:
            p, grad = table[h]
            new = {m:v*p % P for m,v in tab.items()}
            for m,v in tab.items():
                for i,x in enumerate(grad):
                    bit = 1 << i
                    if not m & bit:
                        new[m | bit] = (new.get(m | bit,0)+v*x) % P
            tab = new
        out.append(tab.get((1 << j)-1,0))
    return out


def rank(mat):
    pivots = {}
    for row in mat:
        for col in range(len(row)):
            v = row[col]
            if not v:
                continue
            if col not in pivots:
                pivots[col] = [a*pow(v,-1,P) % P for a in row]
                break
            row = [(a-b*v) % P for a,b in zip(row,pivots[col])]
    return len(pivots)


for j in range(1,6):
    n = 3*j
    summary = []
    for c in range(n+1):
        basis = list(profiles(c))
        null = sum(len(mu) < j for mu in basis)
        mat = [row(n,j,c,basis) for _ in range(len(basis)+3)]
        assert all(all(x == 0 for mu,x in zip(basis, v) if len(mu)<j)
                   for v in mat)
        r = rank(mat)
        assert r+null == len(basis), (n,j,c,r,null)
        summary.append((len(basis),r,null))
    print(f"N={n} pairs={j}, (dimension, rank, nullity) for c=0..{n}")
    print(summary)
