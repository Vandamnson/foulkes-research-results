"""Test the cubic receiver in Section 2 on explicit symmetric squares."""
from itertools import combinations, combinations_with_replacement, product
from math import comb


def det(rows):
    a = [list(row) for row in rows]
    n = len(a)
    sign = prev = 1
    for k in range(n-1):
        if not a[k][k]:
            p = next((i for i in range(k+1,n) if a[i][k]), None)
            if p is None:
                return 0
            a[p], a[k] = a[k], a[p]
            sign = -sign
        for i in range(k+1,n):
            for j in range(k+1,n):
                t = a[i][j]*a[k][k] - a[i][k]*a[k][j]
                assert t % prev == 0
                a[i][j] = t//prev
        prev = a[k][k]
    return sign*a[-1][-1]


def test(r):
    A = comb(r+1,2)
    T = A+r
    U = range(1,r+1)
    ix = list(combinations_with_replacement(U,2))
    symbols = ix + [(0,i) for i in U] + [(0,0)]
    col = {x:i for i,x in enumerate(symbols)}

    def sym(v,w):
        ans = [0]*(T+1)
        for j in v:
            for k in w:
                ans[col[tuple(sorted((j,k)))]] += 1
        return ans

    z = (0,)
    probes = [(i,) for i in U] + list(combinations(U,2)) + [(i,) for i in U]
    assert len(probes)==T
    square = [sym(v,v) for v in probes]
    mixed = [[2*c for c in sym(z,v)] for v in probes]
    assert all(not v[-1] for v in square+mixed)
    top = sym(z,z)
    signed = det(square[:A]+mixed[A:]+[top])
    assert abs(signed)==2**A
    assert T*2+2==(r+1)*(r+2)
    # Three copies plus fresh cofactors.
    labels = 3*(T+A*r)
    assert 3*(2*A+r+A*r)==r*(3*(r+2)+3*A)
    print('rank',r,'single block absolute coefficient',abs(signed),
          'support of (6)',labels,'order',3*(r+2)+3*A)
    if r > 3:
        return
    # Exhaust all placements of old colors on these square probes.
    # Multiplication by the last row makes the determinant nonzero
    # only if both factors there have color 0.
    nz = 0
    choices = [(1,),z]
    for mask in product((0,1), repeat=T):
        rows = [(mixed if mark else square)[i] for i,mark in enumerate(mask)]
        for u,t in product(choices,repeat=2):
            value = det(rows+[sym(u,t)])
            if value:
                assert sum(mask)==r and u==t==z
                nz += 1
    assert nz>0
    # With an old u and at most one full hit on any other label,
    # at least two blocks still demand a mark there.
    for hit in (-1,0,1,2):
        assert sum(i!=hit for i in range(3))>1
    print(' ',4*2**T,'mark patterns on a block, nonzero',nz)


for rank in range(1,9):
    test(rank)
