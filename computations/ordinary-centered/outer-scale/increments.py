"""Compare joint block contributions with exact ordinary increments at small sizes."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys

# Use the earlier multiset recurrence and Weyl extraction.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scalar-channel"))
from direct import ordinary,weight,atoms,shifts


@cache
def bounded(v,l,limit):
    if not l:
        return int(not v)
    if not 3*l<=sum(v)<=limit*l:
        return 0
    n=0
    for t in range(1,l+1):
        for u in atoms(tuple(x//t for x in v),limit):
            if sum(u)>=3:
                rem=tuple(sorted((x-t*y for x,y in zip(v,u) if x!=t*y),reverse=True))
                n+=bounded(rem,l-t,limit)
    assert n%l==0
    return n//l


@cache
def raw(mu,l,limit):
    if not mu:
        return int(not l)
    if len(mu)>l:
        return 0
    n=0
    for shift,sign in shifts(len(mu)):
        v=tuple(x+y for x,y in zip(mu,shift))
        if min(v)>=0:
            n+=sign*bounded(tuple(sorted(filter(None,v),reverse=True)),l,limit)
    assert n>=0
    return n


@cache
def horizontal(mu,d):
    return tuple(tuple(x-y for x,y in zip(mu,ds) if x>y)
                 for ds in product(*(range(x-y+1) for x,y in zip(mu,mu[1:]+(0,))))
                 if sum(ds)==d)


@cache
def rows(mu,sizes,l,limit):
    if not sizes:
        return raw(mu,l,limit)
    return sum(rows(r,sizes[1:],l,limit) for r in horizontal(mu,sizes[0]))


def contribution(mu,shape,l,limit):
    # Jacobi-Trudi and repeated Pieri.
    total=0
    for shift,sign in shifts(len(shape)):
        v=tuple(x+y for x,y in zip(shape,shift))
        if min(v)>=0:
            total+=sign*rows(mu,tuple(sorted(filter(None,v),reverse=True)),l,limit)
    assert total>=0
    return total


def parts(n,cap):
    if not n:
        yield ()
    for u in range(1,min(n,cap)+1):
        for rest in parts(n-u,u):
            yield (u,)+rest


def test(i,cutoff,limit):
    a=i-1
    stats=Counter()
    # Pair/triple blocks fit. These toy cutoffs are independent of
    # the numerical choices in the asymptotic theorem.
    assert 3*cutoff<=i and limit<=a
    for b in range(cutoff+1):
        for l in range(cutoff+1-b):
            p=i-l-b
            assert p-2*l>=2*b
            if l:
                # Check the projected transfer estimate on every step.
                for z in (limit,limit+1):
                    pmin=p-2*l+1
                    assert (pmin-z)*(pmin-1-2*b)>2*b*(z+1)
    for d in range(i,i+(limit-1)*cutoff+1):
        for mu in parts(d,d):
            if len(mu)>3 or mu[0]+d>a*a or mu[0]<i-cutoff:
                continue
            def mult(j,t):
                return ordinary(j,t,(j*t-d,)+mu)
            K=mult(i,a)-mult(i-1,a)
            C=mult(a,i)-mult(a,i-1)
            assert K>=0 and C>=0
            lower=0
            active=set()
            for b in range(cutoff+1):
                for l in range(cutoff-b+1):
                    if not 2*l<=d-i-b<=(limit-1)*l:
                        continue
                    for nu in parts(b,b):
                        shape=(i-l-b,)+tuple(2*x for x in nu)
                        coeff=contribution(mu,shape,l,limit)
                        lower+=coeff
                        if coeff:
                            active.add(b)
                            stats["two tail rows"]+=int(len(nu)==2)
            assert lower<=K,(a,i,mu,lower,K)
            stats["shapes"]+=1
            stats["positive bound"]+=int(lower>0)
            stats["several double counts"]+=int(len(active)>1)
            stats["tight positive"]+=int(K==lower>0)
            stats["positive cap"]+=int(C>0)
    print("sites",i,"max nonsingletons",cutoff,"ordinary cap",limit,dict(sorted(stats.items())),flush=True)
    weight.cache_clear()


if __name__=="__main__":
    test(11,2,3)
    test(15,3,4)
    test(18,4,4)
