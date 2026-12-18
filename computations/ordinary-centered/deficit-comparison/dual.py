"""Rational model, computed by the alternating Euler sum of the bilinear equations."""
from functools import cache
from math import factorial as fac
from full import classes, chi, strips, ordinary, clean
from cluster import hw, parts
from criterion import bound
from monomials import grid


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


def run():
    count=mono=nonzero=0
    ref=grid(5,5)
    for n in range(3,8):
        for c in range(3,9):
            for q in range(3,min(5,c)+1,2):
                for m in range(min(10,q*(n-3))+1):
                    for beta in parts(m,q):
                        if len(beta)>n-3:continue
                        nu=(q,)*(n-2-len(beta))+tuple(q-i for i in reversed(beta) if i!=q)
                        v=dual(n,c,q,beta)
                        assert clean(v)==clean(ordinary(n,c,nu)),(n,c,q,beta)
                        count+=1
                        nonzero+=len(hw(v))
                        if max(n,c)<=5:
                            r={lam[0]:h for lam,h in ref[n,c].items() if lam[1:]==nu}
                            j={(n*c-sum(nu)-i)//2:h for i,h in hw(v).items()}
                            assert r==j
                            mono+=1
    print('dual vs ordinary complete tail characters',count)
    print('nonzero multiplicities',nonzero,'direct monomial tail checks',mono)
    count=0
    for q in [3,5,7]:
        for a in range(q,11):
            for d in (1,2):
                for m in range(min(9,a)+1):
                    for beta in parts(m,q):
                        if len(beta)>a-3: continue
                        pol=dual(a,a+d,q,beta)
                        assert sum(pol)<=bound(a,d,q,m)*chi(beta,(1,)*m)
                        assert max(hw(pol),default=-10**6)<=(2*m-q+d+1)*a-m*m
                        count+=1
    print('source dimension and highest weight bounds',count)


if __name__=='__main__':
    run()
