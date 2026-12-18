"""Independent recurrence for the restricted and free characters after slicing."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mixed-center'))
from mixed import mixed,perms
assert __debug__


def desc(x):
    return tuple(sorted(x,reverse=True))


@cache
def weight(x,y,f,n):
    # f=None removes the bound on a mode, n=None uses the free slice.
    w=x+y
    size=sum(w)
    if not size:
        return 1
    if n==0:
        return 0
    val=0
    for z in product(*(range(t+1) for t in w)):
        k=sum(z)
        if not k:
            continue
        a=sum(z[:len(x)])
        b=k-a
        if f is not None and a-b>f:
            continue
        if n is None and (k<2 or a==b==1):
            continue
        copies=min(t//p for t,p in zip(w,z) if p)
        if n is not None:
            copies=min(copies,n)
        for j in range(1,copies+1):
            rest=tuple(t-j*p for t,p in zip(w,z))
            val+=k*weight(desc(rest[:len(x)]),desc(rest[len(x):]),f,
                          None if n is None else n-j)
    # Apply the total-degree Euler derivative to the product of geometric series.
    assert val%size==0
    return val//size


@cache
def shifts(r,s,finite):
    C=Counter({x+y:p*q for x,p in perms(r) for y,q in perms(s)})
    if finite:
        for i,j in ([(i,None) for i in range(r+s)]+
                    [(i,j) for i in range(r) for j in range(r,r+s)]):
            for vec,coeff in list(C.items()):
                if coeff:
                    C[tuple(t-int(k==i or k==j) for k,t in enumerate(vec))]-=coeff
    return tuple((vec,c) for vec,c in C.items() if c)


def coefficient(mu,eta,f=None,n=None):
    val=0
    for vec,c in shifts(len(mu),len(eta),n is not None):
        w=tuple(t+p for t,p in zip(mu+eta,vec))
        if min(w,default=0)>=0:
            val+=c*weight(desc(w[:len(mu)]),desc(w[len(mu):]),f,n)
    return val


def labels(r,maxsum,bound):
    for w in product(range(bound+1),repeat=r):
        if desc(w)==w and sum(w)<=maxsum:
            yield w


def check():
    total=eq=less=lost=eqedge=checks=0
    for n in (3,4,5,6):
        for f in (1,2,3,4):
            for r in (1,2):
                for s in range(min(2,n-1-r)+1):
                    for mu in labels(r,8,7):
                        for eta in labels(s,4,3):
                            L=n*f+sum(eta)-sum(mu)
                            if L<mu[0]:
                                continue
                            val=coefficient(mu,eta,f,n)
                            cap=coefficient(mu,eta,f)
                            full=coefficient(mu,eta)
                            assert 0<=val<=cap<=full,(n,f,mu,eta,val,cap,full)
                            if n*f+sum(eta)<=13:
                                assert val==mixed(n,f,1,(L,)+mu,eta)
                                checks+=1
                            if mu[0]<=f:
                                assert cap==full
                            bound=sum(mu+eta)+mu[0]+max(eta,default=0)
                            if bound<2*(n+1):
                                assert val==cap
                                eq+=1
                            if bound==2*(n+1) and val<cap:
                                eqedge+=1
                            total+=1
                            less+=val<cap
                            lost+=cap<full
    print('Finite labels',total,'independent mixed checks',checks,'site equalities predicted',eq)
    print('Loss at site bound',less,'of which at first possible level',eqedge,'loss at mode bound',lost)
    assert eqedge and lost
    count=strict=0
    for c,q,l in [(2,1,0),(2,2,0),(2,1,1),(2,1,2),(4,1,1)]:
        for r in (1,2):
            for mu in labels(r,5,5):
                for beta in labels(l,4,c):
                    for f in (1,3,None):
                        u=coefficient(mu,beta,f)
                        v=coefficient(mu,(c,)*q+beta,f)
                        assert 0<=u<=v,(mu,beta,c,q,f,u,v)
                        strict+=u<v
                        count+=1
    print('Prepending even rows',count,'checks,',strict,'strict')


if __name__=='__main__':
    check()

