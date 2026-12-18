"""Integer multiset/Weyl calculations and independent centered traces."""
from collections import Counter
from functools import cache
from itertools import permutations
from pathlib import Path
import sys

base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'two-anchors'))
from spaces import centered

@cache
def steps(n):
    return [(tuple(j-i for i,j in enumerate(p)),(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:]))
            for p in permutations(range(n))]

def atoms(v,limit):
    if not v:
        yield ()
    else:
        for x in range(min(v[0],limit)+1):
            for y in atoms(v[1:],limit-x):
                yield (x,)+y

@cache
def wt(n,c,positive,v):
    # Newton's formula. Positive atoms exclude the zero scalar monomial.
    area=sum(v)
    if area>n*c or (positive and area<n):return 0
    if n==0:return 1
    s=0
    for t in range(1,n+1):
        bound=tuple(x//t for x in v)
        for m in atoms(bound,c):
            if positive and not any(m):continue
            u=tuple(sorted((x-t*y for x,y in zip(v,m)),reverse=True))
            s+=wt(n-t,c,positive,u)
    assert s%n==0
    return s//n

def ordinary(n,c,lam):
    # First letter set to one.
    value=0
    assert n*c==sum(lam)
    for d,sign in steps(len(lam)):
        w=tuple(x+i for x,i in zip(lam,d))
        if min(w)<0:continue
        value+=sign*wt(n,c,False,tuple(sorted(w[1:],reverse=True)))
    assert value>=0
    return value

def free(N,H,rho):
    val=0
    for d,sign in steps(len(rho)):
        w=tuple(x+i for x,i in zip(rho,d))
        if min(w)<0:continue
        val+=sign*wt(N,H,True,tuple(sorted(w,reverse=True)))
    assert val>=0
    return val

def box(k,M):
    if not k:yield ()
    else:
        for x in range(M+1):
            for tail in box(k-1,x):yield (x,)+tail

def finite(a,k,H,E):
    assert E%2==0 and k*E>H
    b=a+1
    m=b
    M=m-(k+1)*E
    l=(m,)*k
    D=centered(b,l)-centered(a,l)
    Z=centered(a,l[1:])
    count=total=best=0
    for rho in box(k,M):
        if sum(rho)<a-k:continue
        tau=tuple(M-x for x in reversed(rho) if x<M)
        if not centered(k+1,tau):continue
        f=free(a-k,H,rho)
        count+=int(f>0)
        total+=f
        best=max(best,f)
    assert best<=total<=D
    print(a,k,H,E,count,best,total,Z,total-Z,D,D-Z,flush=True)

def family(a,k,s=1):
    b=a+1
    mu=(b,)*k+(2,)*s
    lam=(a*b-sum(mu),)+mu
    assert lam[0]>=b and len(lam)<=a
    D=centered(b,mu)-centered(a,mu)
    Z=centered(a,mu[1:])
    S=ordinary(a,b,lam)
    T=ordinary(b,a,lam)
    assert S==centered(a,mu)>0 and T-S>=D-Z and Z>0
    print(a,b,lam,S,T,D,Z,D-Z,flush=True)

if __name__=='__main__':
    print('a,b,lambda,S,T,D,Z,D-Z')
    for a,k,s in [(5,3,1),(7,3,1),(7,4,1),(7,5,1),(9,3,1)]:
        family(a,k,s)
        wt.cache_clear()
    print('a,k,H,E,number,max,sum,Z,sum-Z,D,D-Z')
    for a in (11,13,15,17,19,21):
        finite(a,3,5,2)
