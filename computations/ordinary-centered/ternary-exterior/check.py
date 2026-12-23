"""Exterior mixed characters, the discrete support bound and the finite cap test."""
from pathlib import Path
import sys
from collections import Counter
from functools import cache
from heapq import nsmallest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ternary-deviations'))
from exact import reference, splits, correction
from cluster import parts, wedge
assert __debug__


@cache
def distinct(k,d,M,Q,p,h,twist):
    if not k:
        return int(M == Q == sum(p) == sum(h) == 0)
    if k>Q+sum(p)+sum(h) or M+Q+sum(p)-sum(h)>k*d:
        return 0
    total = 0
    for t in range(1,k+1):
        for i,a in splits(p,t):
            for j,b in splits(h,t):
                cap = d+j-i
                sign = -1 if t%2==0 and (twist or i+j==0) else 1
                for u in range(int(i+j==0),min(cap,Q//t)+1):
                    for v in range(min(cap-u,M//t)+1):
                        total += sign*distinct(k-t,d,M-t*v,Q-t*u,a,b,twist)
    assert total%k==0 and total>=0
    return total//k


@cache
def raw(n,d,M,Q,p,h,twist):
    out = 0
    for k in range(min(n,Q+sum(p)+sum(h))+1):
        r = n-k
        base = r*(r-1)//2
        if base>M:
            continue
        for v,c in enumerate(wedge(d,r)[:M-base+1]):
            out += c*distinct(k,d,M-base-v,Q,p,h,twist)
    return out


def mixed(lam,n,c,r,twist=True):
    _,B,q,*tail = lam+(0,)*(n-len(lam))
    gamma = tuple(i-r for i in tail if i>r)
    eta = tuple(r-i for i in tail[::-1] if i<r)
    return sum(v*raw(n,c-r,*mon,twist)
               for mon,v in correction(B-r,q-r,gamma,eta,True))


@cache
def minimum(N,p,q):
    # Costs multiplied by q at slope p/q. No coordinate >=N is needed.
    costs = nsmallest(N,(q*v+p*i for i in range(N) for v in range(N)))
    return sum(costs),costs[-1]


def legal_diagrams(a,b):
    for lam in parts(a*b):
        if 3<=len(lam)<=a and sum(lam[2:])<=13:
            yield lam


def main():
    total = Counter()
    for a,b,r,bound in ((3,4,1,3),(4,5,1,4),(5,6,1,4),(4,6,1,4),
                        (4,5,3,5),(5,6,3,5),(6,7,1,3)):
        seen = Counter()
        for lam in legal_diagrams(a,b):
            B,q = lam[1:3]
            M,Q = B-r,q-r
            if Q<0:
                continue
            m = sum(abs(v-r) for v in lam[3:])+r*(a-len(lam))
            if m+r*(b-a)>bound:
                continue
            S,T = (reference(lam,n,c) for n,c in ((a,b),(b,a)))
            for n,c,ref in ((a,b,S),(b,a,T)):
                assert ref==mixed(lam,n,c,r),(lam,n,c,r,ref)
                seen['matched'] += 1
                seen['positive'] += ref>0
                seen['sign-sensitive'] += ref!=mixed(lam,n,c,r,False)
                seen['both-alphabets'] += len(lam)>3 and lam[3]>r and (
                    len(lam)<n or lam[-1]<r)
            N = a-m
            if N<1:
                continue
            supports = 9*(2*M+N)*(2*Q+N) >= 8*N**3
            allowed = False
            for u,v in ((1,1),(3,2),(2,1),(5,2),(3,1),(4,1)):
                F,cost = minimum(N,u,v)
                supports &= v*M+u*Q>=F
                allowed |= cost>=u and v*M+u*Q<F-cost+v*(a-r+1)
            if not supports:
                assert S==0
                seen['source-excluded'] += 1
            A0 = a*a-sum(lam[1:])
            if A0>=B and allowed:
                s0 = reference((A0,)+lam[1:],a,a)
                assert s0 == S <= T, (a,b,r,lam,s0,S,T)
                seen['propagated'] += 1
                seen['propagated-positive'] += S>0
                seen['positive-beyond-width'] += S>0 and B>a
        print('a b r',a,b,r,'matched',seen['matched'],'positive',seen['positive'])
        total.update(seen)
        raw.cache_clear()
        distinct.cache_clear()
    for k,v in sorted(total.items()):
        print(k,v)
    assert min(total[k] for k in ('positive-beyond-width','sign-sensitive',
                                   'both-alphabets','source-excluded'))>0


if __name__=='__main__':
    main()
