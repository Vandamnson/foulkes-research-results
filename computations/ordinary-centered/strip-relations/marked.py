"""Polynomial coefficient test for (23) and (24), without highest weights."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb
from tableaux import monomials, reduce_column


def dec(m,i):
    assert m[i]>0
    return m[:i]+(m[i]-1,)+m[i+1:]


def expansion(cols,h):
    # Ordinary monomial coordinates on forms, so (LQ)_m is sum L_i Q_{m-e_i}.
    zero = (0,)*h
    coeffs = {(zero,()):1}
    for m in cols:
        step = Counter()
        for (l,s),c in coeffs.items():
            for i,r in enumerate(m):
                if r:
                    ll = l[:i]+(l[i]+1,)+l[i+1:]
                    step[ll,tuple(sorted(s+(dec(m,i),)))] += c
        coeffs = step
    return coeffs


def rank(a,n,h):
    inputs = monomials(n,h)
    residual = monomials(n-1,h)
    plane = {(a,)+(0,)*(h-1),(a-1,1)+(0,)*(h-2)}
    first,both,full = {},{},{}
    size = 0
    for cols in combinations_with_replacement(inputs,a-1):
        u = expansion(cols,h)
        for m in residual:
            size += 1
            # One new letter at exponent one in the last coordinate only.
            direct = expansion(tuple(b+(0,) for b in cols)+(m+(1,),),h+1)
            f = Counter()
            g = Counter()
            for (l,s),c in u.items():
                f[l+(1,),tuple(sorted([j+(0,) for j in s]+[m+(0,)]))] += c
                for i,k in enumerate(m):
                    if not k:
                        continue
                    ll = l[:i]+(l[i]+1,)+l[i+1:]
                    ss = tuple(sorted([j+(0,) for j in s]+[dec(m,i)+(1,)]))
                    g[ll+(0,),ss] += c
            assert f+g == direct
            reduce_column(first,dict(f))
            reduce_column(both,{(l,s):c for (l,s),c in direct.items()
                                if l[-1] or l[:-1] not in plane})
            if n>=a:
                assert reduce_column(full,dict(direct)) is None
    assert size == len(residual)*comb(len(inputs)+a-2,a-1)
    assert len(first)<=len(both)<=size
    if h==2:
        assert len(first)==size
    return size,size-len(first),size-len(both)


if __name__=='__main__':
    print("a n h columns nullity(24) nullity(23)")
    for t in [(2,3,2),(3,4,2),(4,5,2),(5,6,2),(2,3,4),(3,4,3),(3,5,3)]:
        print(*t,*rank(*t),flush=True)
    print("Control outside the theorem, n < a")
    t = (3,2,3)
    data = rank(*t)
    assert data[1]>0
    print(*t,*data)
