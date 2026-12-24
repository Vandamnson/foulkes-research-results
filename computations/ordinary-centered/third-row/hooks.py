"""Reverse hook tableaux, branching paths and character assignment bounds."""
from collections import Counter
from functools import cache
from itertools import permutations
from math import factorial,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-sites"))
from classes_check import assign,frobenius,parts,chi
assert __debug__


@cache
def paths(lam,mu):
    if len(mu)>len(lam) or any(a<b for a,b in zip(lam,mu)):
        return 0
    if lam==mu:
        return 1
    total=0
    for j,c in enumerate(lam):
        if j+1==len(lam) or c>lam[j+1]:
            child=lam[:j]+((c-1,) if c>1 else ())+lam[j+1:]
            total+=paths(child,mu)
    return total


def shifted(lam,p,q):
    # Reverse hook tableaux, with row length p and q boxes under the corner.
    @cache
    def arm(i,t):
        if t==p:
            return 1
        return sum((lam[j]-t)*arm(j,t+1) for j in range(i+1))

    @cache
    def leg(i,t):
        if t>q:
            return 1
        return sum((lam[j]+t)*leg(j,t+1) for j in range(i))

    return sum(lam[i]*arm(i,1)*leg(i,1) for i in range(len(lam)))


def check(top):
    tally=Counter()
    for t in range(1,top+1):
        for lam in parts(t):
            h=max(len(lam),lam[0])
            dim=paths(lam,())
            assert dim==chi(lam,(1,)*t)
            for r in range(1,t+1):
                sums=0
                for q in range(r):
                    hook=(r-q,)+(1,)*q
                    f=paths(lam,hook)
                    n=shifted(lam,r-q,q) if q<len(lam) else 0
                    assert n*dim==factorial(t)//factorial(t-r)*f,(lam,hook)
                    assert n*r**r<=(12*(h*r+t))**r
                    sums+=f
                    tally["hook equalities"]+=1
                    tally["nonzero"]+=n>0
                assert sums<=dim
            if t>10:
                continue
            a,b=frobenius(lam)
            for labels in permutations(b):
                hooks=tuple(zip(a,labels))
                m=tuple(i+j+1 for i,j in hooks)
                for rho in parts(t):
                    _,w=assign(hooks,rho)
                    # w <= exp(E(m)) (2h/t)^(t-number of cycles).
                    assert w*prod(j**j for j in m)<=t**len(rho)*(2*h)**(t-len(rho))
                    tally["assignment tests"]+=1
                    tally["mixed lengths"]+=len(set(rho))>1 and w>0
        assign.cache_clear()
    return tally


if __name__=="__main__":
    data=check(14)
    for key in sorted(data):
        print(key,data[key])
    assert min(data.values())>0
