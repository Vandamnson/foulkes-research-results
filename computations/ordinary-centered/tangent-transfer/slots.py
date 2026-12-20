"""Full slot transfer ranks, a cap warning and direct tests for the first kernel."""
from collections import Counter
from itertools import combinations_with_replacement,product
from math import comb

from square import extract, split
from flags import monomials,reduce_column


def supported(m,A):
    """Kernel basis after projecting away the coefficient space A."""
    bank = {}
    vectors = []
    for f in m:
        col = {key:c for key,c in extract({f:1}).items() if not A(key[0])}
        k = reduce_column(bank,col,{f:1})
        if k:
            vectors.append(k)
    return vectors


def transfers(a,n,h):
    letters = monomials(n,h)
    size = comb(len(letters)+a-1,a)
    m = list(combinations_with_replacement(letters,a))
    assert len(m)==size
    tangent = lambda v: sum(v[1:])<=1
    line = lambda v: tangent(v) or sum(v[1:])==2 and v[1]>=1
    U = supported(m,tangent)
    V = supported(m,line)
    if n>=a:
        assert len(U)==len(letters)
        expected = {tuple(sorted(((n,)+(0,)*(h-1),)*(a-1)+(f,),reverse=True)) for f in letters}
        assert all(set(v)<=expected for v in U)
    piv = {}
    for v in V:
        reduce_column(piv,split(v))
    if n>=a:
        assert len(V)==len(piv)
    print(a,n,h,size,len(U),len(V),len(piv),flush=True)


def early(a,m,h):
    """Weight p <= m+1 in K_m, by direct product evaluation."""
    count = 0
    groups = {}
    for v in combinations_with_replacement(monomials(m,h),a):
        wt = tuple(map(sum,zip(*v)))
        if sum(wt[1:])<=m+1:
            count += 1
            reduce_column(groups.setdefault(wt,{}),split({v:1}))
    assert count==sum(map(len,groups.values()))
    print(a,m,h,len(groups),count,flush=True)


def high(a,n,h,r):
    # The lemma tests all large coefficients in the first slot. Use unsymmetrized
    # individual variables in that slot and differentiate the others explicitly.
    letters = monomials(n,h)
    m = list(combinations_with_replacement(letters,a))
    vs = supported(m,lambda g:sum(g[1:])<=r)
    number = 0
    for F in vs:
        residual = {}
        for t,c in F.items():
            for i,f in enumerate(t):
                if sum(f[1:])>=a:
                    residual.setdefault(f,Counter())[t[:i]+t[i+1:]] += c
        for R in residual.values():
            number += 1
            assert all(sum(w[1:])<r for w,q in extract(R))
    print(a,n,h,r,len(vs),number,flush=True)


def warning():
    # a=3, n=2: the determinant squared in three slots is killed by
    # extraction. Its support is empty although all slots are needed.
    from flags import signs
    f = Counter()
    for (p,c),(q,d) in product(signs(3),repeat=2):
        m = tuple(sorted((tuple(int(j==u)+int(j==v) for j in range(3))
                          for u,v in zip(p,q)),reverse=True))
        f[m] += c*d
    assert any(f.values()) and not extract(f)
    print("below the threshold (3,2) determinant squared has zero transfer")


if __name__=='__main__':
    print("a n h total tangent enlarged canonical-on-enlarged")
    for case in [(2,2,3),(2,3,3),(2,4,4),(3,3,3),(3,4,3),(3,5,3),
                 (3,4,4),(4,4,3),(4,5,3)]:
        transfers(*case)
    print("a m h weights variables-in-tested-weights")
    for case in [(3,2,4),(4,3,4),(5,4,4),(6,5,3)]:
        early(*case)
    print("a n h r supported high-coefficients")
    for a,n,h in [(2,3,3),(3,3,3),(3,4,3),(4,4,3)]:
        for r in range(a):
            high(a,n,h,r)
    warning()
