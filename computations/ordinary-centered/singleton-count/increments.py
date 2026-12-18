"""Exact finite checks of the two increments, singleton split and strip bound."""
from collections import Counter
from itertools import permutations,product
from functools import cache
from math import prod
assert __debug__


@cache
def powers(l,F,n,w):
    # n nonempty sites. The allowed total sizes are l through F.
    if n<0 or not l*n<=sum(w)<=F*n: return 0
    if n<=1: return 1
    out=0
    for k in range(1,n+1):
        for u in product(*(range(i//k+1) for i in w)):
            if not l<=sum(u)<=F:continue
            v=tuple(sorted((i-k*j for i,j in zip(w,u) if i>k*j),reverse=True))
            out+=powers(l,F,n-k,v)
    assert out%n==0
    return out//n


@cache
def shifts(mu,W):
    t=len(mu)
    vals=Counter()
    for perm in permutations(range(t)):
        s=(-1)**sum(i>j for k,i in enumerate(perm) for j in perm[k+1:])
        for I in product(range(1+int(W)),repeat=t):
            v=tuple(x+perm[i]-i-I[i] for i,x in enumerate(mu))
            if min(v)>=0:
                vals[v]+=s*(-1)**sum(I)
    return tuple((v,u) for v,u in vals.items() if u)


@cache
def coef(mu,l,F,n,W=True):
    return sum(u*powers(l,F,n,tuple(sorted((i for i in v if i),reverse=True)))
               for v,u in shifts(mu,W))


def M(mu,n,F):
    return sum(coef(mu,1,F,i) for i in range(n+1))


def strips(mu,size):
    for lost in product(*(range(x-y+1) for x,y in zip(mu,mu[1:]+(0,)))):
        if sum(lost)==size: yield tuple(x-y for x,y in zip(mu,lost))


def smaller(mu):
    return tuple(v for v in mu if v)


def pole(mu,n,F):
    # Expand the complete series before Weyl extraction, with
    # the first singleton removed. Compute the rest by the product
    # over its actual monomials in a truncated dictionary.
    targets=shifts(mu,True)
    shape=tuple(max(v[i] for v,s in targets) for i in range(len(mu)))
    zero=(0,)*len(mu)
    coeff={(0,zero):1}
    for u in product(*(range(i+1) for i in shape)):
        if not 1<=sum(u)<=F or (sum(u)==1 and u[0]): continue
        changes=Counter()
        for (j,v),x in coeff.items():
            for k in range(1,n-j+1):
                w=tuple(a+k*b for a,b in zip(v,u))
                if any(r>l for r,l in zip(w,shape)): break
                changes[j+k,w]+=x
        coeff.update({key:coeff.get(key,0)+v for key,v in changes.items()})
    return [sum(s*coeff.get((j,(v[0]-(n-j),)+v[1:]),0) for v,s in targets)
            for j in range(n+1)]


def run():
    N=low=hi=splits=neg=0
    for a,mu in [(7,(8,3,1)),(8,(10,4,1)),(8,(10,5,2)),(9,(10,6,1,1)),
                 (9,(10,10,1)),(11,(13,12,2)),(12,(15,9,3,1))]:
        t=len(mu)
        assert a*a>=sum(mu)+mu[0]
        top=sum(mu)
        ks=[]
        ts=[]
        for n in range(a+1,mu[0]+2):
            K=coef(mu,1,a,n)
            T=M(mu,a,n)-M(mu,a,n-1)
            assert K==M(mu,n,a)-M(mu,n-1,a)>=0 and T>=0
            ks.append(K)
            ts.append(T)
            assert sum(ks)-sum(ts)==M(mu,n,a)-M(mu,a,n)>=0
            vmin=1+t+(top+mu[0]+a-1)//a
            L=0
            for v in range(vmin,n+1):
                for z in strips(mu,n-v):
                    val=coef(smaller(z),2,a,v)
                    assert val>=0
                    low+=1
                    L+=val
            assert K>=L
            upper=0
            for z in strips(mu,n):
                upper+=sum(coef(smaller(z),2,top,j,False)
                           for j in range(sum(z)//2+1))
            assert upper>=T
            hi+=1
            if a<=8 and n==a+1:
                vals=pole(mu,n,a)
                assert sum(vals)==K
                splits+=1
                neg+=sum(i<0 for i in vals)
            N+=1
        print('a',a,'lower parts',mu,'K',ks,'cap increments',ts)
        powers.cache_clear()
    print('increments',N,'strip lower summands',low,'upper bounds',hi)
    print('independent singleton expansions',splits,'negative summands',neg)


if __name__=='__main__':
    run()

