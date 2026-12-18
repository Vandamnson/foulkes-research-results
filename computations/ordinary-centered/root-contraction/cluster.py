"""Binary character computations. Index i is the weight L-2i in a centered list."""
from collections import Counter, defaultdict
from functools import lru_cache
from math import comb


def parts(n,w=None):
    if w is None:
        w=n
    if not n:
        yield ()
    for j in range(min(n,w),0,-1):
        for tail in parts(n-j,j):
            yield (j,)+tail


def add(a,b,s=1):
    if len(a)<len(b):
        a,b=(s*x for x in b),a
        a=tuple(a)
        s=1
    assert not b or (len(a)-len(b))%2==0
    d=(len(a)-len(b))//2
    v=list(a)
    for i,t in enumerate(b):
        v[i+d]+=s*t
    return tuple(v)


def mul(a,b):
    if not a or not b:
        return ()
    v=[0]*(len(a)+len(b)-1)
    for i,t in enumerate(a):
        for j,u in enumerate(b):
            v[i+j]+=t*u
    return tuple(v)


@lru_cache(None)
def G(d,r):
    # Sym^r U_d
    if d<0 or r<0:
        return ()
    if not d or not r:
        return (1,)
    a,b=G(d-1,r),G(d,r-1)
    v=list(a)+[0]*r
    for i,h in enumerate(b):
        v[i+d]+=h
    return tuple(v)


def hw(v):
    return {len(v)-1-2*i:t-(v[i-1] if i else 0)
            for i,t in enumerate(v[:(len(v)+1)//2]) if t!=(v[i-1] if i else 0)}


def wedge(d,r):
    return G(d-r+1,r)


