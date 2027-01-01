"""Exact rank witnesses for the substitutions in Proof.md.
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


def check(D,d,l,extra=0):
    H = d+3*D-3
    p = l+1+(H+1)//2
    N = p+extra
    assert l+2<p<=N<P
    blocks = [(u,v,z,H-4*u-3*v-r)
              for u in range((D-1)//2+1) for v in range(D-2*u)
              for r in range(d+1) for z in combinations_with_replacement(range(l),r)]
    expanded = [(j,alpha) for j,(_,v,z,h) in enumerate(blocks)
                for alpha in combinations_with_replacement(range(N-1),v)]

    def evaluations(y):
        t,s = sum(y)%P, sum(a**4 for a in y)%P
        z = [sum(a*b for a,b in zip(row,y))%P for row in rows]
        return [pow(s,u,P)*pow(t,pad,P)*prod(z[k] for k in word)%P
                for u,v,word,pad in blocks]

    # Center powers of the fixed cubes. Including the last two forms
    # still gives a Vandermonde matrix on the p chosen columns.
    rows = []
    for k in range(l):
        raw = [pow(j,3*k+6,P) for j in range(1,N+1)]
        rows.append([(N*t-sum(raw))%P for t in raw])
    roots = [a for a in range(P) if a**3%P==1]
    assert len(roots)==3
    pivots = {}
    for factors in product(roots,repeat=p):
        y = [j*v%P for j,v in enumerate(factors,1)]+[0]*extra
        insert(pivots,evaluations(y))
        if len(pivots)==len(blocks):
            break
    assert len(pivots)==len(blocks)

    # Vary c and the p-element set. Pull back a basis of the scalar
    # ring on the centered space along projection from N variables.
    rng = Random(331*D+11*d+l+extra)
    pivots = {}
    for _ in range(3*len(expanded)+40):
        y = [0]*N
        for j in [0]+rng.sample(range(1,N),p-1):
            y[j] = rng.randrange(1,P)
        b = evaluations(y)
        c = [(a**3-y[-1]**3)%P for a in y[:-1]]
        insert(pivots,[b[i]*prod(c[j] for j in alpha)%P for i,alpha in expanded])
        if len(pivots)==len(expanded):
            break
    assert len(pivots)==len(expanded)
    expected = sum(comb(N+v-2,v) for u in range((D-1)//2+1)
                   for v in range(D-2*u))*comb(l+d,d)
    assert expected==len(expanded)
    print(D,d,l,p,N,len(blocks),len(pivots),flush=True)


if __name__=='__main__':
    print('D d l p N fixed-cubes-rank full-rank')
    for s in [(2,0,2),(2,1,1),(2,2,2),(2,3,2),(2,4,1),(2,4,2),(2,4,2,2),
              (2,4,3),(3,1,1),(3,2,1),(3,1,2,2),(3,2,2),(3,3,1,1)]:
        check(*s)
