"""Exact rank witnesses for the substitutions in Interpolation.md.
Use every scalar monomial and every polynomial in the extra column
of the indicated degrees, with no symmetry assumption.
"""
from itertools import combinations_with_replacement, product
from math import prod, comb
from random import Random

P = 1009
assert all(P%i for i in range(2,32)) and __debug__


def insert(rows, v):
    for i in range(len(v)):
        if v[i] % P == 0:
            continue
        if i not in rows:
            d = pow(v[i], -1, P)
            rows[i] = [x*d % P for x in v]
            break
        factor = v[i]
        v = [(a-factor*b) % P for a,b in zip(v,rows[i])]


def check(D,q,l,extra=0):
    H = q+2*D-2
    m = l+H+1+extra
    assert m<P
    blocks = [(u,v,z,H-3*u-2*v-r)
              for u in range((D-1)//2+1) for v in range(D-2*u)
              for r in range(q+1) for z in combinations_with_replacement(range(l),r)]
    expanded = [(j, alpha) for j,(_,v,z,pad) in enumerate(blocks)
                for alpha in combinations_with_replacement(range(m),v)]

    def evaluations(y):
        t,s = sum(y)%P, sum(a**3 for a in y)%P
        z = [sum(a*b for a,b in zip(row,y))%P for row in rows]
        return [pow(s,u,P)*pow(t,pad,P)*prod(z[k] for k in word)%P
                for u,v,word,pad in blocks]

    # One fixed choice of squares. Every set of l+2 columns gives a
    # Vandermonde matrix once the two extra rows have been included.
    rows = [[pow(j,2*k+4,P) for j in range(1,m+1)] for k in range(l)]
    pivots = {}
    for eps in product((-1,1),repeat=m):
        insert(pivots,evaluations([j*v for j,v in enumerate(eps,1)]))
        if len(pivots)==len(blocks):
            break
    assert len(pivots)==len(blocks)

    # Vary all squares. A full rank minor modulo P gives a nonzero
    # integer minor, so this test certifies rank in characteristic zero.
    rng = Random(331*D+11*q+l+extra)
    pivots = {}
    for _ in range(len(expanded)+20):
        y = [rng.randrange(P) for _ in range(m)]
        b = evaluations(y)
        insert(pivots, [b[i]*prod(y[j]**2 for j in alpha)%P for i,alpha in expanded])
        if len(pivots)==len(expanded):
            break
    assert len(pivots)==len(expanded)
    expected = sum(comb(m+v-1,v) for u in range((D-1)//2+1)
                   for v in range(D-2*u))*comb(l+q,q)
    assert expected==len(expanded)
    print(D,q,l,m,len(blocks),len(pivots),flush=True)


if __name__=='__main__':
    print('D q l m fixed-squares-rank full-rank')
    for s in [(2,1,1),(2,2,2),(2,3,2),(2,4,1),(2,4,2),(2,4,2,1),
              (2,5,2),(3,1,1),(3,2,1),(3,2,2),(3,3,1),(3,6,1)]:
        check(*s)
