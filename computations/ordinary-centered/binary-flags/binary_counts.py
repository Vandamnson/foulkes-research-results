"""Exact plethysm coefficients from integer monomial counts and the Weyl alternant."""
from functools import cache
from itertools import permutations
from collections import Counter

@cache
def monomials(total, rank):
    if rank == 0:
        return ((),) if total == 0 else ()
    return tuple((i,)+b for i in range(total+1) for b in monomials(total-i,rank-1))

def partitions(total, rank, cap=None):
    if rank == 0:
        if total==0:
            yield ()
        return
    if cap is None:
        cap = total
    for i in range(min(total,cap), -1, -1):
        if total > i*rank:
            break
        for b in partitions(total-i,rank-1,i):
            yield (i,)+b

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

@cache
def pleth(n,c,r):
    if n == 0:
        return {(0,)*r: 1}
    d = Counter()
    for s in range(1,n+1):
        for w in monomials(c,r):
            ws = tuple(x*s for x in w)
            for u,m in pleth(n-s,c,r).items():
                d[add(ws,u)] += m
    assert all(m%n==0 for m in d.values())
    return {u:m//n for u,m in d.items()}

@cache
def shifts(r):
    return tuple((tuple(w-i for i,w in enumerate(p)), (-1)**sum(i>j for l,i in enumerate(p) for j in p[l+1:]))
                 for p in permutations(range(r)))

def coefficient(ch,lam):
    return sum(e*ch.get(add(lam,w),0) for w,e in shifts(len(lam)))
