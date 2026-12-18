"""Exact Schur extraction using small complements at the excessive sites."""
from collections import Counter
from functools import cache
from math import factorial,prod
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'second-width'))
from vertices import det
from monomials import partitions,compositions,sign


@cache
def low(i,k,w):
    """Coefficient of s_tau for Sym^i or exterior^i of H_{<=k-1}."""
    assert i>=1 and k>0
    if k==1:
        return {():1} if w%2 or i==1 else {}
    if i==1:return {((d,) if d else ()):1 for d in range(k)}
    if k==2:
        if w%2:return {((d,) if d else ()):1 for d in range(i+1)}
        return {(1,)*i:1,(1,)*(i-1):1}
    states=[Counter() for _ in range(i+1)]
    states[0][(0,)*i]=1
    for degree in range(k):
        for v in compositions(degree,i):
            for j in (range(1,i+1) if w%2 else range(i,0,-1)):
                for key,val in states[j-1].items():
                    states[j][tuple(x+y for x,y in zip(v,key))]+=val
    answer={}
    alt=[(pi,sign(pi)) for pi in permutations(range(i))]
    for nu in states[i]:
        if tuple(sorted(nu,reverse=True))!=nu:continue
        mult=sum(s*states[i][tuple(x+p-h for h,(x,p) in enumerate(zip(nu,pi)))]
                 for pi,s in alt)
        assert mult>=0
        if mult:answer[tuple(x for x in nu if x)]=mult
    return answer


@cache
def cycles(n,degree):
    terms=[]
    for cls in partitions(n,n,n):
        z=prod(k**v*factorial(v) for k,v in Counter(cls).items())
        vals=[1,-1]+[0]*degree
        for j in cls:
            for t in range(j,len(vals)):
                vals[t]+=vals[t-j]
        terms.append((factorial(n)//z,vals))
    return terms


@cache
def centered(j,rho,mu=()):
    """Schur skew trace on the standard representation."""
    assert j>=1 and all(x>=y for x,y in zip(rho,mu)) and len(mu)<=len(rho)
    size=len(rho)
    if not size:return 1
    # Delete empty top rows in the skew diagram.
    if mu and rho[0]==mu[0]:return centered(j,rho[1:],mu[1:])
    if not mu and size>=j:return 0
    pad=mu+(0,)*(size-len(mu))
    indices=[[x-y-i+h for h,y in enumerate(pad)] for i,x in enumerate(rho)]
    total=0
    for mult,v in cycles(j,rho[0]+size):
        total+=mult*det([[v[c] if c>=0 else 0 for c in row] for row in indices])
    x,rem=divmod(total,factorial(j))
    assert rem==0 and x>=0
    return x


def terms(j,cap,rho):
    """Unsigned terms, including order zero. valid padding ensures j-i>=1."""
    assert len(rho)<j and sum(rho)+max(rho,default=0)<=j*cap
    out=[centered(j,rho)]
    w=max(rho,default=0)
    k=w-cap
    if k<1:return out
    for i in range(1,min(j,1+sum(rho)//(cap+1))):
        if sum(rho[:i])<i*(cap+1):break
        t=0
        for tau,m in low(i,k,w).items():
            if tau and tau[0]>w:continue
            mu=tuple(w-x for x in reversed(tau+(0,)*(i-len(tau))))
            mu=tuple(x for x in mu if x)
            if len(mu)>len(rho) or any(u>v for u,v in zip(mu,rho)):continue
            t+=m*centered(j-i,rho,mu)
        out.append(t)
    return out


def ordinary(j,cap,rho):
    return sum((-1)**i*z for i,z in enumerate(terms(j,cap,rho)))


def test_small():
    from monomials import grid
    # All lengths <=4, all parameters <=6, with the indicated excess.
    N=6
    F=grid(N,4)
    count=Counter()
    for j in range(2,N+1):
        for cap in range(2,N+1):
            for lam in partitions(j*cap,min(j,4),j*cap):
                if len(lam)>1 and lam[1]>cap+4:continue
                vals=terms(j,cap,lam[1:])
                assert ordinary(j,cap,lam[1:])==F[j,cap][lam[1:]],(j,cap,lam,vals)
                count[len(vals)-1]+=1
    print('direct monomial comparisons by last index',dict(sorted(count.items())))


def test_examples():
    print('a b rho | source uncapped target | target unsigned terms')
    for a,k,h in [(6,2,1),(8,2,2),(9,2,2),(10,2,2),(11,2,3),(12,2,3),
                  (9,3,1),(11,3,2),(13,3,2),(15,3,3),(12,4,1),(16,4,2)]:
        H=1+k*(h+1)
        for b in (a+1,a+k):
            for width in (1,2):
                if width==2 and H<2+k*(h+1): # add one more full-height column when possible
                    L=H+1
                else:L=H
                rho=(a+k,)*h+(width,)*(L-h)
                if L>=a or sum(rho)+rho[0]>a*b:continue
                assert len(rho)>=width+k*(h+1)
                S=ordinary(a,b,rho)
                u=centered(a,rho)
                v=terms(b,a,rho)
                t=sum((-1)**i*x for i,x in enumerate(v))
                assert 0<=S<=u<=t
                print(a,b,rho,'|',S,u,t,'|',v,flush=True)


if __name__=='__main__':
    assert __debug__
    test_small()
    test_examples()
