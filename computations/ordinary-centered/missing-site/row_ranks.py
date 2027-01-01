#!/usr/bin/env python3
"""Exact integer rank tests for Row.md, focused on nu=(q).

Each monomial is replaced by its average over the permutation of sites.
The Schur space S_(B,q) is realized by the orthogonal projection onto
ker E_12 inside Sym^B ⊗ Sym^q, equivalent to row symmetrization after
column alternation. Orbit totals are integer coordinates. All ranks use
exact integer elimination. These small examples test Sections 1, 3, 4,
which require no string inequalities.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement, permutations
from math import factorial, gcd, prod


@lru_cache(None)
def poly(n, factors):
    if not factors:
        return {(0,)*n: 1}
    ans = defaultdict(int)
    for p,c in poly(n,factors[:-1]).items():
        for i,a in enumerate(factors[-1]):
            if a:
                ans[p[:i]+(p[i]+1,)+p[i+1:]] += c*a
    return {p:c for p,c in ans.items() if c}


def products(basis, degree):
    return combinations_with_replacement(basis, degree)


def ell(n, i):
    return tuple(n*int(k==i)-1 for k in range(n))


def edge(n, i):
    return tuple(int(k==i)-int(k==n-1) for k in range(n))


def tensor(n, xs, ys):
    ans = defaultdict(int)
    # Average over permutations among equivalent columns of input factors,
    # then sort all sites to take the final average.
    ypoly=poly(n,ys)
    classes = defaultdict(list)
    for i in range(n):
        classes[tuple(y[i] for y in ys) if ys else ()].append(i)
    xp = defaultdict(int)
    for p,c in poly(n,xs).items():
        pp = list(p)
        for group in classes.values():
            for i,v in zip(group, sorted(p[j] for j in group)):
                pp[i]=v
        xp[tuple(pp)] += c
    for p,c in xp.items():
        if c:
            for q,d in ypoly.items():
                ans[tuple(sorted(zip(p,q)))] += c*d
    return {m:c for m,c in ans.items() if c}


def op(p, dx):
    out = defaultdict(int)
    for m,c in p.items():
        for j,(x,y) in enumerate(m):
            a = y if dx==1 else x
            if a:
                mm = m[:j]+((x+dx,y-dx),)+m[j+1:]
                out[tuple(sorted(mm))] += a*c
    return {m:c for m,c in out.items() if c}


def projector(p, B,q):
    # E_12^r, then E_21^r, on weight B−q. Clear common denominator.
    den = factorial(q)*prod(B-q+j+1 for j in range(1,q+1))
    out=defaultdict(int)
    f=den
    for r in range(q+1):
        t=p
        for _ in range(r):
            t=op(t,-1)
        for m,c in t.items():
            out[m] += f*c
        if r<q:
            div=(r+1)*(B-q+r+2)
            assert f % div == 0
            f=-f//div
            p=op(p,1)
    g={m:c for m,c in out.items() if c}
    assert not op(g,1)
    return g


class Rank:
    def __init__(self):
        self.pivots={}
    def add(self, p):
        p=dict(p)
        while p:
            lead=min(p)
            if lead not in self.pivots:
                g=gcd(*p.values())
                self.pivots[lead] = {m:c//g for m,c in p.items()}
                return
            old=self.pivots[lead]
            a,b=old[lead],p[lead]
            g=gcd(a,b)
            a,b=a//g,b//g
            tmp=defaultdict(int,{m:c*a for m,c in p.items()})
            for m,c in old.items():
                tmp[m] -= b*c
            p={m:c for m,c in tmp.items() if c}
    def __len__(self):
        return len(self.pivots)


def perm_invariants(m,s,q):
    # S_m on Sym^s(U_m+1) tensor Sym^q U_m.
    def series(sig, j):
        seen=set()
        a=[1]+[0]*j
        for i in range(m):
            if i in seen:
                continue
            h=i
            length=0
            while h not in seen:
                seen.add(h)
                h=sig[h]
                length+=1
            for i0 in range(length,j+1):
                a[i0]+=a[i0-length]
        return a
    total=0
    for sig in permutations(range(m)):
        coeffs=series(sig,max(s,q))
        total+=sum(coeffs[:s+1])*coeffs[q]
    assert total%factorial(m)==0
    return total//factorial(m)


def check(n,q,K,C,U):
    N=n-2
    B=n+K
    assert C<=K and 0<=U<=C and C<=n-q and 1<=q<=3 and (q<=2 or N>=3)
    V=tuple(edge(n,j) for j in range(n-1))
    L=(tuple(int(i<=1)-2*int(i==n-1) for i in range(n)),)+V[2:]
    assert all(v[0]==v[1] and sum(v)==0 for v in L)
    H=Rank()
    HC=Rank()
    high=0
    count=0
    for u in range(K+1):
        t=K-u
        d=0 if t==0 else (C-u if u<U else 1)
        s=t-d
        assert s>=0
        # At t=0 use the degree-q part of the ring generated in degrees 2,...,N.
        high+=perm_invariants(N-1,s,q) if t else int(2<=q<=N)
        for xs in products(V,s):
            for ys in products(L if t else V,q):
                p=projector(tensor(n,(ell(n,0),)*(n+u)+(ell(n,1),)*d+xs,ys),B,q)
                H.add(p)
                HC.add({m:c for m,c in p.items() if (0,0) not in m})
                count+=1
    defect=len(H)-len(HC)
    assert 0<=defect<=high
    print(n,q,K,C,U,count,len(H),len(HC),defect,high,flush=True)
    poly.cache_clear()


if __name__=='__main__':
    print('n q K C U generated rank covered_rank missing_rank row_bound')
    for args in ((4,1,2,2,1),(4,2,2,2,2),(5,1,3,3,2),(5,2,2,2,2),
                 (5,2,3,3,2),(5,3,3,2,2),(6,1,4,4,3),(6,2,4,4,3),
                 (6,2,5,4,3),(6,3,4,3,2)):
        check(*args)
