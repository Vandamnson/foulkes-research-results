"""Compare split coefficient formula with unsliced mixed characters of both signs."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'exterior-boundary'))
from marked import split_shifts,dual_jt,compact,reduce_degree
from mixed import mixed,mixed_weight
assert __debug__


@cache
def powers(n,k,F,eps,x,z,y):
    # Choose one power on n pure sites and one on k sites using at
    # least one bounded letter. Signs unchanged on both site sets.
    if min(n,k)<0 or k>sum(z+y): return 0
    if k==0 and (z or y): return 0
    if k+n==0: return int(not x)
    t=k or n
    total=0
    for j in range(1,t+1):
        for a in product(*(range(i//j+1) for i in x+z+y)):
            u,v,w=a[:len(x)],a[len(x):len(x+z)],a[len(x+z):]
            if bool(k)!=bool(any(v+w)) or sum(u+v)-sum(w)>F: continue
            xx,zz,yy=reduce_degree(x,u,j),reduce_degree(z,v,j),reduce_degree(y,w,j)
            total+=eps**(j-1)*powers(n if k else n-j,k-j if k else 0,F,eps,xx,zz,yy)
    assert total>=0 and total%t==0
    return total//t


@cache
def tensor(n,F,eps,x,factors):
    if not factors: return powers(n,0,F,eps,x,(),())
    k,g=factors[0]
    out=0
    for u in product(*(range(i+1) for i in x)):
        c=powers(k,0,g,eps,compact(u),(),())
        if c:
            out+=c*tensor(n,F,eps,reduce_degree(x,u,1),factors[1:])
    return out


def split(n,F,eps,mu,sigma,xi):
    m=sum(sigma+xi)
    leading=n*F+sum(xi)-sum(mu+sigma)
    assert leading>=mu[0]
    terms=[]
    for r in range(m+1):
        terms.append(sum(val*powers(n-m+r,m-r,F,eps,x,z,y)
                         for x,z,y,val in split_shifts(mu,sigma,xi)))
    ref=mixed(n,F,eps,(leading,)+mu+sigma,xi)
    assert sum(terms)==ref>=0
    s=0
    # dual_jt(lam) represents the Schur function of the transpose via
    # exterior powers. Using symmetric powers instead gives lam itself.
    for U,p in dual_jt(sigma,F-1):
        for V,q in dual_jt(xi,F+1):
            for x,z,y,val in split_shifts(mu,(),()):
                s+=p*q*val*tensor(n-m,F,eps,x,U+V)
    assert s==terms[0]
    return terms


def run():
    for eps in (-1,1):
        counts=Counter()
        for a,q,c,sigma,beta in ((5,1,0,(1,1),()),(6,2,0,(2,1),()),
                                   (5,1,2,(1,),(1,)),(5,2,2,(),()),
                                   (6,1,2,(2,1),()),(5,1,1,(2,),(1,)),
                                   (5,2,1,(1,),()),(6,3,1,(1,1),()),
                                   (5,1,3,(),(1,))):
            if (-1)**c!=eps: continue
            b=a+q
            assert a>=3+len(sigma+beta)
            for j in range(2,6):
                for i in (j,j+1):
                    mu=(i,j)
                    if a*(b-c)+sum(beta)-sum(mu+sigma)<i: continue
                    S=split(a,b-c,eps,mu,sigma,beta)
                    T=split(b,a-c,eps,mu,sigma,(c,)*q+beta if c else beta)
                    assert 0<=sum(S)<=sum(T)
                    counts['pairs']+=1
                    counts['ties']+=int(i==j)
                    counts['positive sources']+=int(sum(S)>0)
                    counts['changed by corrections']+=int(S[0]!=sum(S))+int(T[0]!=sum(T))
                    counts['negative terms']+=sum(x<0 for x in S+T)
            mixed_weight.cache_clear()
            powers.cache_clear()
        print('Sign',eps,sorted(counts.items()))


if __name__=='__main__':
    run()
