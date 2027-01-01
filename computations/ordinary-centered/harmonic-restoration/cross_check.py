#!/usr/bin/env python3
"""Small exact and finite-field checks for Cross.md.

Enumerate ordered monomials with prescribed site and row weights.
Impose site highest and low highest equations, optionally the low
contractions. Check the raw contraction family directly on these
equations. The Casimir expansion is tested independently on monomials.
These finite tests are consistency checks, not an asymptotic proof.
"""
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from random import Random

rng = Random(20270101)
prime = 1000003


def partitions(n, rows, cap=None):
    if rows == 0:
        if n == 0:
            yield ()
        return
    if cap is None:
        cap = n
    for i in range((n+rows-1)//rows,min(n,cap)+1):
        for tail in partitions(n-i,rows-1,i):
            yield (i,)+tail


def boards(margins,sites):
    """Row and column sum constraints, using sorted letter lists."""
    if not margins:
        if not any(sites):
            yield ()
        return
    for inds in combinations_with_replacement(range(len(sites)),margins[0]):
        counts = Counter(inds)
        rem = tuple(v-counts[i] for i,v in enumerate(sites))
        if min(rem)<0:
            continue
        row = tuple(counts[i] for i in range(len(sites)))
        for tail in boards(margins[1:],rem):
            yield (row,)+tail


def basis(high_low_x,high_low_y,rho,tau,n,loss):
    p = rho+(0,)*(n-len(rho))
    q = (0,)*(n-len(tau))+tau[::-1]
    assert all(a*b == 0 for a,b in zip(p,q))
    for ids in combinations_with_replacement(range(n),loss):
        add = Counter(ids)
        pos = tuple(v+add[i] for i,v in enumerate(p))
        neg = tuple(v+add[i] for i,v in enumerate(q))
        yield from product(boards(high_low_x,pos),boards(high_low_y,neg))


def shift(m,changes):
    z = [list(u) for u in m]
    for j,i,k in changes:
        z[j][i] += k
    return tuple(map(tuple,z))


def site(pair,i,j,side=None):
    """Site matrix unit E_ij, either diagonal or one alphabet alone."""
    for a,m in enumerate(pair):
        if side is not None and side!=a:
            continue
        x,y,sgn = (j,i,1) if side is not None or a==0 else (i,j,-1)
        for l,row in enumerate(m):
            if row[x]:
                t = shift(m,[(l,x,-1),(l,y,1)])
                yield (t,pair[1]) if a==0 else (pair[0],t), sgn*row[x]


def row(pair,side,i,j):
    for l,count in enumerate(pair[side][j]):
        if count:
            t = shift(pair[side],[(j,l,-1),(i,l,1)])
            yield (t,pair[1]) if side==0 else (pair[0],t), count


def contract(pair,i,j):
    for l,(x,y) in enumerate(zip(pair[0][i],pair[1][j])):
        if x*y:
            yield (shift(pair[0],[(i,l,-1)]),shift(pair[1],[(j,l,-1)])), x*y


def multiply(pair,i,j):
    for l in range(len(pair[0][i])):
        yield (shift(pair[0],[(i,l,1)]),shift(pair[1],[(j,l,1)])),1


def raw(pair,slots):
    out = {pair:1}
    for i,j in slots:
        z = defaultdict(int)
        for y,c in out.items():
            for t,d in contract(y,i,j):
                z[t] += c*d
        out = z
    return out


def independent(col, pivots):
    a = {j:v%prime for j,v in col.items() if v%prime}
    while a:
        j = min(a)
        v = a[j]
        if j not in pivots:
            scale = pow(v,-1,prime)
            pivots[j] = {k:y*scale%prime for k,y in a.items()}
            return True
        for k,y in pivots[j].items():
            z=(a.get(k,0)-v*y)%prime
            if z:
                a[k] = z
            else:
                a.pop(k,None)
    return False


def columns(pair,h,k,loss,with_low=True,with_raw=False):
    n = len(pair[0][0])
    r,s = map(len,pair)
    c = defaultdict(int)
    for i in range(n-1):
        for x,v in site(pair,i,i+1):
            c[0,i,x]+=v
    for a,r0,start in ((0,r,h),(1,s,k)):
        for i in range(start,r0-1):
            for x,v in row(pair,a,i,i+1):
                c[1+a,i,x]+=v
    if with_low:
        for i,j in product(range(h,r),range(k,s)):
            for x,v in contract(pair,i,j):
                c[3,i,j,x]+=v
    if with_raw:
        slots = [(i,j) for i,j in product(range(r),range(s)) if i<h or j<k]
        for p in combinations_with_replacement(slots,loss):
            for x,v in raw(pair,p).items():
                c[4,p,x]+=v
    return c


def height_bound(a,b,l):
    # For skew a/b, column height at most l iff a[i+l]<=b[i].
    return (all(x>=y for x,y in zip(a,b))
            and all(x<=y for x,y in zip(a[l:],b)))


def stacked_tests():
    count = monomials = sharp = forbidden = 0
    losses = Counter()
    specs = [
        (2,2,1,1,5,2,2),
        (3,2,1,1,5,3,2),
        (3,3,1,1,6,2,2),
        (3,3,1,2,7,3,2),
        (4,3,1,1,7,3,2),
        (3,4,1,1,7,2,3),
        (3,3,0,1,6,2,2),
    ]
    for r,s,h,k,n,p,q in specs:
        for loss in range(min(p,q)+1):
            for rho,tau in product(partitions(p-loss,r),partitions(q-loss,s)):
                for i,j in product(range(p+1),range(q+1)):
                    labels = product(partitions(i,h),partitions(p-i,r-h),
                                     partitions(j,k),partitions(q-j,s-k))
                    for u,sg,v,th in labels:
                        cells = list(basis(u+sg,v+th,rho,tau,n,loss))
                        if not cells: continue
                        count += 1
                        monomials += len(cells)
                        height = (height_bound(sg,rho[h:],h+k)
                                  and height_bound(th,tau[k:],h+k))
                        pivots = {}
                        for pair in cells:
                            independent(columns(pair,h,k,loss),pivots)
                        dim = len(cells)-len(pivots)
                        if not height:
                            assert not dim
                            pivots = {}
                            for pair in cells:
                                independent(columns(pair,h,k,loss,False),pivots)
                            forbidden += len(cells)-len(pivots)
                            continue
                        if not dim:
                            continue
                        losses[loss] += dim
                        sharp += (not height_bound(sg,rho[h:],h+k-1) or
                                  not height_bound(th,tau[k:],h+k-1))


                        if loss:
                            pivots = {}
                            for pair in cells:
                                assert independent(columns(pair,h,k,loss,True,True),pivots)
    assert sharp and forbidden and losses[2]
    print("site-highest stacks / monomials",count,monomials)
    print("kernel dimension by loss",sorted(losses.items()))
    print("sharp-height stacks / forbidden dimension without L_ZW",sharp,forbidden)


def random_monomial(d,n,p):
    data = [[0]*n for _ in range(d)]
    for _ in range(p):
        data[rng.randrange(d)][rng.randrange(n)] += 1
    return tuple(map(tuple,data))


def operator_tests():
    checked = 0
    for r,s in product(range(1,5),repeat=2):
        n = r+s+rng.randrange(3)
        for _ in range(25):
            xy = (random_monomial(r,n,rng.randrange(1,9)),
                  random_monomial(s,n,rng.randrange(1,9)))
            z = defaultdict(int)
            for i,j in product(range(r),range(s)):
                for y,a in contract(xy,i,j):
                    for w,b in multiply(y,i,j):
                        z[w] += 2*a*b
            for i,j in product(range(n),repeat=2):
                for which in (None,0,1):
                    sign = 1 if which is None else -1
                    for y,a in site(xy,i,j,which):
                        for w,b in site(y,j,i,which):
                            z[w] += sign*a*b
            assert not any(z.values())
            checked += 1
    print("integer contraction/site Casimir identities",checked)


if __name__ == "__main__":
    operator_tests()
    stacked_tests()
