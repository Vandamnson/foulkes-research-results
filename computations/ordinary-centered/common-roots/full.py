"""Independent ordinary coefficient oracle via cycle traces and the Weyl denominator."""
from collections import Counter
from functools import cache
from math import factorial as fac, prod
from cluster import parts, add, mul, G, hw, wedge


@cache
def classes(j):
    return [(rho,prod(k**h*fac(h) for k,h in Counter(rho).items())) for rho in parts(j)]


@cache
def chi(nu,rho):
    if not rho:
        return int(not nu)
    # Murnaghan-Nakayama in shifted exponents. Move one bead and re-sort.
    size=len(nu)
    b=[x+size-i-1 for i,x in enumerate(nu)]
    value=0
    for i,x in enumerate(b):
        v=x-rho[0]
        if v<0 or v in b:
            continue
        new=b[:i]+b[i+1:]+[v]
        new.sort(reverse=True)
        tau=tuple(y for j,h in enumerate(new) if (y:=h-size+j+1))
        value+=(-1)**(new.index(v)-i)*chi(tau,rho[1:])
    return value


@cache
def trace(n,c,m):
    # In transverse degree m, n! m! times the binary coefficient of p_rho.
    if not n:
        return {():(1,)} if not m else {}
    ans={}
    for k in range(1,n+1):
        for j in range(min(c,m//k)+1):
            prev=trace(n-k,c,m-k*j)
            if not prev:
                continue
            factor=fac(n-1)//fac(n-k)*(fac(m)//fac(m-k*j))
            expanded={}
            for rho,pol in prev.items():
                q=[0]*(n*c-m+1)
                for i,b in enumerate(pol):
                    for step in range(i,i+k*(c-j)+1,k):
                        q[step]+=b
                expanded[rho]=q
            for eta,z in classes(j):
                assert factor%z==0
                v=factor//z
                cycle=tuple(k*h for h in eta)
                for rho,pol in expanded.items():
                    key=tuple(sorted(rho+cycle,reverse=True))
                    a=ans.setdefault(key,[0]*len(pol))
                    for i,b in enumerate(pol):
                        a[i]+=v*b
    return ans


@cache
def strips(nu):
    # All ways to remove a vertical strip. Repeated lengths use a suffix.
    if not nu:
        return [((),0)]
    k=nu.count(nu[0])
    return [((nu[0],)*(k-j)+((nu[0]-1,)*j if nu[0]>1 else ())+mu,j+i)
            for j in range(k+1) for mu,i in strips(nu[k:])]


@cache
def branch(n,c,nu):
    m=sum(nu)
    if m>n*c:
        return ()
    result=[0]*(n*c-m+1)
    for rho,p in trace(n,c,m).items():
        h=chi(nu,rho)
        for i,t in enumerate(p):
            result[i]+=h*t
    den=fac(n)*fac(m)
    assert all(x%den==0 and x>=0 for x in result)
    return tuple(x//den for x in result)


@cache
def ordinary(n,c,nu):
    # Multiply by prod_i (1-z_i)(1-z_i/q), then by 1-q.
    m=sum(nu)
    ans=Counter()
    for tau,i in strips(nu):
        for mu,j in strips(tau):
            sign=(-1)**(i+j)
            for b,v in enumerate(branch(n,c,mu)):
                ans[b-j]+=sign*v
                ans[b-j+1]-=sign*v
    out=[0]*(n*c-m+1)
    for b in range(max(nu,default=0),(n*c-m)//2+1):
        assert ans[b]>=0
        for i in range(b,n*c-m-b+1):
            out[i]+=ans[b]
    return tuple(out)


def clean(pol):
    if not any(pol):
        return ()
    j=next(i for i,y in enumerate(pol) if y)
    return tuple(pol[j:len(pol)-j])


def includes(a,b):
    return all(i>=0 for i in hw(add(a,b,-1)).values())


