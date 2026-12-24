"""Check a hook split and entropy bound on nested diagrams."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import prod, factorial as fac, isqrt, comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import parts
assert __debug__


@cache
def height(p):
    return tuple(sum(u>=i for u in p) for i in range(1,max(p,default=0)+1))


@cache
def f(p):
    if not p:
        return 1
    return sum(f(tuple(x for x in p[:j]+(u-1,)+p[j+1:] if x))
               for j,u in enumerate(p) if j+1==len(p) or p[j+1]<u)


def falling(n,h):
    return fac(n)//fac(n-h)


@cache
def split(p,k):
    a=[0]*4
    z=height(p)
    arms=tuple(max(0,u-k) for T in (p,z) for u in T[:k]+(0,)*max(k-len(T),0))
    out=[1]*4
    for i,u in enumerate(p):
        for j in range(u):
            group=2*(i>=k)+(j>=k)
            a[group]+=1
            out[group]*=u-j+z[j]-i-1
    assert prod(out)*f(p)==fac(sum(p))
    assert a[1]+a[2]==sum(arms)
    extra=Q(out[1]*out[2],prod(map(fac,arms)))
    assert extra>=1
    return arms,out,extra


def main():
    cnt=Counter()
    for d in range(1,13):
        shapes=[q for m in range(d) for q in parts(m)]
        for p in parts(d):
            for q in shapes:
                if len(q)>len(p) or any(x>y for x,y in zip(q,p)):
                    continue
                h=d-sum(q)
                H=max(p[0],len(p))
                for k in {1,2,isqrt(d)}:
                    n,pieces,extra=split(p,k)
                    m,sub,_=split(q,k)
                    loss=[x-y for x,y in zip(n,m)]
                    l=sum(loss)
                    dquot=Q(f(q)*falling(d,h),f(p))
                    P=prod(falling(x,y) for x,y in zip(n,loss))
                    assert dquot==Q(prod(pieces),prod(sub))
                    assert dquot<=extra*P*(2*d)**(k*k)*d**(h-l)
                    assert P* d**l<= H**l * (d+1)**(2*k+2)*falling(d,l)
                    assert dquot*Q(d**h,falling(d,h)*H**h)==Q(f(q),f(p))*Q(d,H)**h
                    cnt["hook partitions"]+=1
                    cnt["core changes"]+=pieces[-1]!=sub[-1]
                    cnt["positive horizontal and vertical losses"]+=sum(loss[:k])*sum(loss[k:])>0
                    cnt["dimension amplification"]+=f(q)*d**h>f(p)*H**h
    for k,v in cnt.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
