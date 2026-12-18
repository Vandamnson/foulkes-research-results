"""Exact character dimensions for the profile comparison."""
from math import prod,factorial
from functools import cache
from collections import Counter
from vertices import det


def shapes(w,h):
    yield ()
    if h:
        for t in range(1,w+1):
            for tail in shapes(t,h-1):
                yield (t,)+tail


def cycles(n,w):
    if not n:
        yield ()
    for i in range(1,min(w,n)+1):
        for y in cycles(n-i,i):
            yield (i,)+y


@cache
def data(n,sign):
    out=[]
    for c in cycles(n,n):
        z=prod(i**s*factorial(s) for i,s in Counter(c).items())
        h=[1,-1]+[0]*50
        for a in c:
            for j in range(a,len(h)):
                h[j]+=h[j-a]
        weight=factorial(n)//z*((-1)**(n-len(c)) if sign else 1)
        out.append((weight,h))
    return out


@cache
def I(n,rho,sign=False):
    if len(rho)>=n:
        return 0
    total=0
    for weight,h in data(n,sign):
        total+=weight*det([[h[v-i+j] if v-i+j>=0 else 0 for j in range(len(rho))]
                           for i,v in enumerate(rho)])
    q,r=divmod(total,factorial(n))
    assert not r and q>=0
    return q


