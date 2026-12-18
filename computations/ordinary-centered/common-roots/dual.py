"""Rational model, computed by the alternating Euler sum of the bilinear equations."""
from functools import cache
from math import factorial as fac
from full import classes, chi, strips
from cluster import hw, parts


@cache
def signed_cycles(n,l,m,odd=True):
    # Binary weights of power-sum coefficient times n! m! for the exterior or symmetric
    # power of the direct sum of U_(l+i) tensor Sym^i Z.
    if not n:
        return {():(1,)} if not m else {}
    ans={}
    for k in range(1,n+1):
        for j in range(m//k+1):
            for rho,pol in signed_cycles(n-k,l,m-k*j,odd).items():
                q=[0]*(n*l+m+1)
                for i,b in enumerate(pol):
                    for step in range(i,i+k*(l+j)+1,k):
                        q[step]+=b
                factor=(-1)**((k-1)*odd)*(fac(n-1)//fac(n-k))*(fac(m)//fac(m-k*j))
                for eta,z in classes(j):
                    assert factor%z==0
                    v=factor//z
                    key=tuple(sorted(rho+tuple(k*h for h in eta),reverse=True))
                    a=ans.setdefault(key,[0]*len(q))
                    for i,b in enumerate(q):
                        a[i]+=v*b
    return ans


@cache
def ambient(n,l,beta,odd=True):
    m=sum(beta)
    num=[0]*(n*l+m+1)
    for rho,vec in signed_cycles(n,l,m,odd).items():
        h=chi(beta,rho)
        for i,v in enumerate(vec):
            num[i]+=v*h
    den=fac(n)*fac(m)
    assert all(v>=0 and v%den==0 for v in num)
    return tuple(v//den for v in num)


@cache
def dual(n,c,q,beta):
    assert c>=q and len(beta)<=n-2 and max(beta,default=0)<=q
    l=c-q
    ans=[0]*(n*l+sum(beta)+1)
    for tau,i in strips(beta):
        for mu,j in strips(tau):
            for k,b in enumerate(ambient(n,l,mu,q%2)):
                ans[k+j]+=(-1)**(i+j)*b
    assert ans==ans[::-1] and all(h>0 for h in hw(ans).values())
    return tuple(ans)


