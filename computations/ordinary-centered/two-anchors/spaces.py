"""Characters and graded counts used by the independent finite checks."""
from collections import Counter
from functools import cache
from math import comb, prod, factorial
from itertools import product
from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(base/'centered-flags'),str(base/'common-roots')]
from check import cycledata,det,parts,interlace,trace
from full import ordinary,chi,classes
from cluster import G

@cache
def uncentered(cyc,nu):
    if len(nu)>sum(cyc):return 0
    if not nu:return 1
    h=[1]+[0]*(nu[0]+len(nu))
    for l in cyc:
        for i in range(l,len(h)):h[i]+=h[i-l]
    return det([[h[u-i+j] if u-i+j>=0 else 0 for j in range(len(nu))]
                for i,u in enumerate(nu)])

@cache
def supports(cyc):
    cnt=Counter(cyc)
    return [(tuple(k for k,n in zip(cnt,nums) for _ in range(n)),
             (-1)**(len(cyc)-sum(nums))*prod(comb(m,n) for m,n in zip(cnt.values(),nums)))
            for nums in product(*(range(m+1) for m in cnt.values()))]

@cache
def occupied(cyc,nu):
    # A permutation has zero trace between distinct support subspaces.
    # Invert over unions of entire cycles.
    if len(nu)>sum(cyc) or sum(cyc)>sum(nu):return 0
    return sum(v*uncentered(sub,nu) for sub,v in supports(cyc))

@cache
def scalar(cyc,H,K):
    a=[1]+[0]*K
    for l in cyc:
        for j in range(l,K+1):a[j]+=a[j-l]
        t=l*(H+1)
        for j in range(K,t-1,-1):a[j]-=a[j-t]
    return tuple(a)

@cache
def site_count(nu,d,H,K):
    nums=[0]*(K+1)
    for cyc,size in cycledata(d):
        z=occupied(cyc,nu)
        if z:
            for j,v in enumerate(scalar(cyc,H,K)):
                nums[j]+=v*z*size
    assert all(v>=0 and v%factorial(d)==0 for v in nums)
    return tuple(v//factorial(d) for v in nums)

@cache
def counts(N,nu,d,H,K):
    if d>min(N,sum(nu)) or d<len(nu):return (0,)*(K+1)
    a=site_count(nu,d,H,K)
    b=G(H,N-d)
    return tuple(sum(a[i-j]*b[j] for j in range(min(i+1,len(b)))) for i in range(K+1))

@cache
def centered(j,mu):
    if len(mu)>=j:return 0
    numerator=sum(v*trace(cyc,mu) for cyc,v in cycledata(j))
    assert numerator>=0 and numerator%factorial(j)==0
    return numerator//factorial(j)

def mult(n,c,m,nu):
    z=ordinary(n,c,nu)
    return z[m]-z[m-1]

def cap(a,m,nu):
    mu=(m,)+nu
    return sum(centered(a,eta) for eta in interlace(mu,a)
               if sum(mu)-sum(eta)>a)

def bounds(a,m,nu,H,K):
    N=a-1
    w=max(nu,default=0)
    R=H+w+2
    J=m-a-1
    assert J<=K and m-2*R<=K
    U=V=0
    for d in range(len(nu),min(N,sum(nu))+1):
        U+=sum(counts(N,nu,d,K,K)[:max(J+1,0)])
        t=J+2+d-2*R
        if t>=0:V+=counts(N,nu,d,H,K)[t]
    return U,V

