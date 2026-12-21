"""Exact finite interval comparison, using independent weight and cycle calculations."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scalar-windows"))
from cancellations import A, B, centered, free, interlace, partitions
from characters import plethysm


def window(a,n,m,nu,b0,vmax):
    p = sum(nu)
    d = m+p
    assert 1<=vmax<=b0<=n and a<b0 and n*a>=2*m+p
    assert m>=n+2 and d>n+1+len(nu)
    mu = (m,)+nu
    gain = errors = keep = 0
    for v in range(1,vmax+1):
        g = m-b0+v
        t = n-b0+1
        gain += A(v,g,nu)-A(v,g-t,nu)
        for j in range(b0,n+1):
            s = m-j+v
            for tau in interlace(nu):
                u = p-sum(tau)
                if u>j-v:
                    errors += B(v,(s+u,)+tau)
            for rho in interlace(mu):
                if sum(rho)==s+p:
                    keep += B(v,rho)
    inc = centered(n,mu)-centered(b0-1,mu)
    Z = sum(centered(n-1,rho) for rho in interlace(mu) if sum(rho)<=d-a-1)
    W = free(n-1,1,m-a-1,nu)
    assert gain-errors==keep and 0<=keep<=inc and 0<=Z<=W
    return gain,errors,W,keep-W,inc-Z


@cache
def direct(a,b,stop,height):
    parts = [list(partitions(d,height)) for d in range(stop+1)]
    return plethysm(a,b,parts),plethysm(b,a,parts)


def check():
    stats = Counter()
    for a,n,stop in [(5,7,15),(6,9,18),(7,10,19),(8,11,21)]:
        source,target = direct(a,n,stop,3)
        for mu in source:
            if len(mu)<2 or mu[0]<n+2:
                continue
            for b0,vmax in product(range(a+1,n+1),[a-1,a]):
                gain,errors,W,lo,centered_lower = window(a,n,mu[0],mu[1:],b0,vmax)
                assert lo<=centered_lower<=target[mu]-source[mu]
                stats["intervals"] += 1
                stats["nonzero errors"] += int(errors>0)
                stats["positive lower bounds"] += int(lo>0)
                stats["negative lower bounds"] += int(lo<0)
    for key in sorted(stats):
        print(key,stats[key])


def example():
    mu = (22,11,1)
    a,n = 11,20
    example = window(a,n,22,mu[1:],12,10)
    control = window(a,n,22,mu[1:],13,10)
    assert example==(587353,102790,440591,43972,413109)
    assert control[3]==-100101
    source,target = direct(a,n,sum(mu),len(mu))
    S,T = source[mu],target[mu]
    assert (S,T)==(611833,1026754)
    assert T-S>=example[-1]>=example[-2]
    print("Full interval G E W lower bound and full centered estimate",*example)
    print("Short interval G E W lower bound and centered estimate",*control)
    print("At (11,20) source target and difference",S,T,T-S)
    first = centered(12,mu)-centered(a,mu)
    Z = sum(centered(11,r) for r in interlace(mu) if sum(r)<=sum(mu)-a-1)
    assert first-Z==34896
    print("At (11,12) increment Z and uniform lower bound",first,Z,first-Z)


if __name__=="__main__":
    check()
    example()
