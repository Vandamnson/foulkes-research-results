"""Evaluate the full signed monomial symmetric functions in the joint
projection witness. Use exact ranks over Q, without selecting leading terms."""
from collections import Counter
from functools import lru_cache
from random import Random
from itertools import chain
from math import gcd
assert __debug__


def partitions(n,cap):
    if n==0:
        yield ()
        return
    for i in range(min(n,cap),0,-1):
        for tail in partitions(n-i,i): yield (i,)+tail


def value(kappa,y):
    m=sum(kappa)
    c=Counter(kappa+(0,)*(m-len(kappa)))
    powers=sorted(c)
    initial=tuple(4*c[j] for j in powers)
    xs=list(chain.from_iterable((z,-z) for z in y))
    assert len(xs)==4*m and sum(xs)==0

    @lru_cache(None)
    def rec(state):
        pos=len(xs)-sum(state)
        if pos==len(xs): return 1
        return sum(xs[pos]**p*rec(state[:j]+(a-1,)+state[j+1:])
                   for j,(a,p) in enumerate(zip(state,powers)) if a)
    v=rec(initial)
    rec.cache_clear()
    return v


def rank(mat):
    rows={}
    for row in mat:
        for j in range(len(row)):
            if not row[j]: continue
            if j not in rows:
                rows[j]=row
                break
            u=rows[j]
            row=[u[j]*s-row[j]*t for s,t in zip(row,u)]
            a=gcd(*row)
            if a: row=[s//a for s in row]
    return len(rows)


if __name__=='__main__':
    rng=Random(5529)
    for m in range(1,9):
        labels=list(partitions(m,m))
        mat=[]
        for _ in labels:
            y=[rng.randint(1,12) for _ in range(2*m)]
            mat.append([value(k,y) for k in labels])
        for d in (2,3,7):
            assert rank([[a**d for a in row] for row in mat])==len(labels)
        print("weight",m,"independent restrictions for d = 2,3,7",len(labels))
