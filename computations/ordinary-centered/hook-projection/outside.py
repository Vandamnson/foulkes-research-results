"""Scalar support after merging a full tall-minor set, up to the uniform range."""
from collections import Counter
from functools import cache,lru_cache
from math import comb,factorial,lcm,prod
from pathlib import Path
from runpy import run_path
base=Path(__file__).resolve().parents[1]
diagonal=run_path(str(base/'one-deficit'/'projection.py'))['diagonal']


@cache
def site(d,h):
    return tuple(comb(h,k)*comb(d+k,k) for k in range(h+1))


@lru_cache(25000)
def prefix(pairs):
    if not pairs:return (1,)
    f=prefix(pairs[:-1])
    g=site(*pairs[-1])
    z=[0]*(len(f)+len(g)-1)
    for j,v in enumerate(g):
        for k,w in enumerate(f):
            z[j+k]+=v*w
    return tuple(z)


@cache
def weights(W):
    L=lcm(*range(1,W+2))
    return tuple((-1)**j*(L//(j+1)) for j in range(W+1))


def scalar(pairs,W):
    f=prefix(pairs)
    assert len(f)==W+1
    return sum(v*w for v,w in zip(f,weights(W)))


def permutations_in_classes(pairs):
    return (prod(factorial(a) for a in Counter(d for d,h in pairs).values())//
            prod(factorial(a) for a in Counter(pairs).values()))


def first(b):
    return (2,)*(b//2-3)+(3,3)


def lists(d,m,lo=1):
    if not d:
        if not m:yield ()
        return
    reps=d.count(d[0])
    for v in range(lo,(m-len(d)+reps)//reps+1):
        for tail in lists(d[1:],m-v,v if reps>1 else 1):
            yield (v,)+tail


def out(b,t):
    n=b//2-1
    L=n-t-2
    mass=0
    for j in range(3):
        if not 0<=L-j<=n-2:continue
        d=(2,)*(L-j)+(3,)*j
        D=b-1-sum(d)
        for m in range(L,b-1):
            for h in lists(d,m):
                pairs=tuple(zip(d,h))
                H=b-1-m
                a=scalar(pairs+((D,H),),b-1)
                z=scalar(pairs+((D-1,H-1),),b-2)
                count=comb(2,j)*comb(n-2,L-j)*permutations_in_classes(pairs)
                mass+=count*comb(b+t-m-1,t+1)
                assert min(a,z)>=0
                yield pairs,a>0,z>0,d==h
    assert mass==comb(n,t+2)*comb(b+t-1,n-1)


if __name__=='__main__':
    for b in range(18,38,2):
        for t in (1,2,3):
            c=Counter((x,y,u) for pairs,x,y,u in out(b,t))
            print('b t',b,t,'outside lists',sum(c.values()),'needing local test',
                  sum(n for (x,y,u),n in c.items() if not(y and (x or u))))
