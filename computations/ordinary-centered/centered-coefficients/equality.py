"""Exact component checks for Boundary.md. Python >= 3.10, no packages."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from boundary import labels, mixed, strips
assert __debug__


def exact_rank(columns):
    """Fraction-free sparse column reduction in characteristic zero."""
    basis = {}
    for col in columns:
        while col:
            index = min(col)
            if index not in basis:
                basis[index] = col
                break
            prev = basis[index]
            a,b = prev[index], col[index]
            row = {k: a*col.get(k,0)-b*prev.get(k,0) for k in col.keys()|prev.keys()}
            g = gcd(*row.values())
            col = {k:x//g for k,x in row.items() if x}
    return len(basis)


def wedge_columns(n,k,h,m):
    """Sym^h B tensor exterior^k B, derivation, then wedge on m positions."""
    for high in combinations_with_replacement(range(n),h):
        for tail in combinations(range(n),k):
            col = Counter()
            for r,x in enumerate(high):
                shorter = high[:r]+high[r+1:]
                for selected in combinations(range(k),m):
                    J = tuple(tail[i] for i in selected)
                    if x in J:
                        continue
                    K = tuple(tail[i] for i in range(k) if i not in selected)
                    sign = (-1)**(sum(selected)-m*(m-1)//2+sum(y<x for y in J))
                    col[shorter, tuple(sorted((x,)+J)), K] += sign
            yield {u:v for u,v in col.items() if v}


def test_wedge():
    from math import comb
    trials = dim = 0
    for k in range(1,7):
        for n in (k,k+1):
            for h in range(1,min(k,4)+1):
                for m in range(k-h+1):
                    rank = exact_rank(wedge_columns(n,k,h,m))
                    assert rank == comb(n+h-1,h)*comb(n,k)
                    trials += 1
                    dim += rank
        n = k+1
        assert exact_rank(wedge_columns(n,k,1,k)) == 1
    print('Wedge maps:',trials,'exact full ranks,',dim,'columns in total')
    print('Outside the bound m<k:',6,'rank-one controls at m=k')


@cache
def plain(n,d,lam):
    """Direct ordinary plethysm. No complement, virtual factors or mixed model."""
    if n==0:
        return int(not lam)
    if len(lam)>n:
        return 0
    if n==1:
        return int(lam==(d,))
    val = sum(sign*plain(n-l,d,nu)
              for l in range(1,n+1) for r,nu,sign in strips(lam,l) if r==d)
    assert val>=0 and val%n==0
    return val//n


def alternant_strips(alpha,step):
    """Direct enumeration of every monomial before straightening."""
    n = len(alpha)
    beads = tuple(r+n-i-1 for i,r in enumerate(alpha))
    coeff = Counter()
    for v in product(*(range(r,-1,-step) for r in beads)):
        if len(set(v))<n:
            continue
        mu = tuple(x+i+1-n for i,x in enumerate(sorted(v,reverse=True)) if x+i+1>n)
        r = (sum(alpha)-sum(mu))//step
        coeff[r,mu] += (-1)**sum(x<y for i,x in enumerate(v) for y in v[i+1:])
    return sorted((r,mu,c) for (r,mu),c in coeff.items() if c)


def check_alternants():
    from boundary import partitions
    count = 0
    for n in range(11):
        for a in partitions(n,n):
            if len(a)>5:
                continue
            for step in range(1,7):
                assert sorted(strips(a,step)) == alternant_strips(a,step)
                count += 1
    print('Adams strip tests by direct alternants:',count)


def direct():
    for a in (6, 8):
        for lam,alpha in labels(a):
            v = plain(a,a+1,lam), plain(a+1,a,lam)
            assert v == mixed(a,alpha)
            print('Direct ordinary and mixed methods agree:',lam,v)


if __name__=='__main__':
    test_wedge()
    check_alternants()
    direct()
