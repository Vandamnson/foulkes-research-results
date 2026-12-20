"""Two calculations of the second-step correction (15) and (17).
Tableaux are symmetric products of monomials. All arithmetic is integral.
"""
from functools import cache
from flags import (add, sub, basis, combine, raising, reduce_column, mult,
                   multiply, monomials, horizontal, flag)


@cache
def highest(side,a,n,w):
    p,q = (a,n) if side=='X' else (n,a)
    pivots = {}
    out = []
    if min(w)>=0:
        for u in basis(p,q,w):
            # An extra trivial tensor factor lets us reuse the marked raise.
            v = reduce_column(pivots,raising(((0,)*len(w),)+u),{u:1})
            if v:
                out.append(v)
    assert len(out)==mult(side,a,n,w)
    return out


@cache
def phi(a,u):
    # Evaluate a monomial in the generators successively, scaled by (a!)^n.
    if not u:
        raise ValueError('This check requires positive grade.')
    if len(u)==1:
        return multiply((u[0],)+((0,)*len(u[0]),)*a,'X')
    out = {}
    for v,c in phi(a,u[1:]).items():
        out = combine(out,1,multiply((u[0],)+v,'X'),c)
    return out


def apply(cols,f):
    ans = []
    for col in cols:
        v = {}
        for u,c in col.items():
            v = combine(v,1,f(u),c)
        ans.append(v)
    return ans


def rank(cols):
    pivots = {}
    for v in cols:
        reduce_column(pivots,v)
    return len(pivots)


def test(a,p,mu):
    u,v = monomials(a,len(mu))[:2]
    nu,lam = sub(mu,u),add(mu,v)
    assert horizontal(lam,v)
    X = highest('X',a,p,mu)
    Y = highest('Y',a,p,mu)
    X0 = highest('X',a,p-1,nu)
    Y0 = highest('Y',a,p-1,nu)
    NX = apply(X0,lambda c:multiply((u,)+c,'X'))
    NY = apply(Y0,lambda c:multiply((u,)+c,'Y'))
    im = apply(Y,lambda c:phi(a,c))
    im0 = apply(Y0,lambda c:phi(a,c))
    old_im = apply(NY,lambda c:phi(a,c))
    assert old_im==apply(im0,lambda c:multiply((u,)+c,'X'))
    assert rank(X+NX+im)==len(X)
    assert rank(Y+NY)==len(Y)
    eps = rank(NX)+rank(im)-rank(NX+im)-rank(old_im)
    # Compute the defect kernel by adding u times each basis vector to a
    # fixed basis of im(phi). The rank gained is the rank on the quotient.
    pivots = {}
    for z in im:
        reduce_column(pivots,z)
    before = len(pivots)
    for z in X0:
        shifted = {tuple(add(u0,(1,)+(0,)*(len(mu)-1)) for u0 in c):d
                   for c,d in z.items()}
        reduce_column(pivots,shifted)
    kernel = len(X0)-rank(im0)-(len(pivots)-before)
    assert kernel==eps and eps>=0
    t = []
    for side,full,old in [('X',X,X0),('Y',Y,Y0)]:
        r = flag(side,a,p+1,lam,2)
        assert r[2]-r[1]==len(full)-len(old)
        t.append(r[2]-r[1])
    assert eps<=t[1]
    print(a,p,mu,len(X),len(Y),rank(im),*t,eps)
    return eps


if __name__=='__main__':
    print('a p mu  X Y rank_phi tX tY epsilon')
    assert test(3,3,(5,2,2))==1
    for a,p,mu in [(3,3,(6,2,1)),(3,3,(7,2,0)),(3,4,(7,3,2)),
                   (3,5,(8,4,3)),(4,4,(9,5,2)),(4,4,(10,4,2)),
                   (4,4,(8,4,4)),(4,4,(9,4,3))]:
        test(a,p,mu)
