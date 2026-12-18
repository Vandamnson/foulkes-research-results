"""Cycle recursion and exact Weyl extraction on small rectangular labels."""
from itertools import permutations
from functools import cache
from math import comb,factorial as fact,prod
from fractions import Fraction as Q
from packed import coefficient
assert __debug__


def comps(total,r):
    if r==1:
        yield (total,)
        return
    for v in range(total+1):
        for w in comps(total-v,r-1):
            yield (v,)+w


@cache
def alpha(d,r):
    return tuple(comps(d,r))


@cache
def weight(n,d,w):
    assert sum(w)==n*d
    if n<=1: return 1
    total=0
    for l in range(1,n+1):
        for u in alpha(d,len(w)):
            v=tuple(a-l*b for a,b in zip(w,u))
            if min(v)>=0:
                total+=weight(n-l,d,tuple(sorted(v,reverse=True)))
    assert total%n==0
    return total//n


@cache
def rectangle(n,d,r):
    assert n*d%r==0
    W=n*d//r
    val=0
    for t in permutations(range(r)):
        w=tuple(sorted((W+t[i]-i for i in range(r)),reverse=True))
        if w[-1]<0: continue
        sign=(-1)**sum(t[i]>t[j] for i in range(r) for j in range(i+1,r))
        val+=sign*weight(n,d,w)
    assert val>=0
    return val


def finite():
    count=alt=strict=positive=0
    for a in range(2,6):
        for b in range(a+1,9):
            for r in range(1,a+1):
                if a*b%r: continue
                s=rectangle(a,b,r)
                t=rectangle(b,a,r)
                if r==3:
                    assert coefficient(a,b)==s and coefficient(b,a)==t
                    alt+=2
                if r<=2: assert s==t
                if r==a: assert s==int(b%2==0)
                if r==a and b%2==0 and b-a<=5:
                    assert t==rectangle(b,b-a,b-a)
                assert s<=t
                count+=1
                strict+=int(s<t)
                positive+=int(s>0)
    for n,d in [(3,9),(8,9),(9,8),(9,10),(10,9),(6,12),(12,6)]:
        assert rectangle(n,d,3)==coefficient(n,d)
        alt+=1
    print('Rectangular labels:',count,'positive sources:',positive,'strict:',strict)
    print('Rank-three packed cross-checks:',alt)


def part(n,m):
    if n==0:
        yield ()
    for v in range(1,min(m,n)+1):
        for q in part(n-v,v):
            yield (v,)+q


def moments():
    count=0
    for n in range(2,14):
        for D in (1,2,5,13,80,12345):
            total=S=f=Q()
            for cls in part(n,n):
                w=Q(D**len(cls),prod(l**cls.count(l)*fact(cls.count(l)) for l in set(cls)))
                total+=w
                S+=w*sum(i*i for i in cls)
                f+=w*cls.count(1)
            assert total==comb(D+n-1,n)
            assert S/total==Q(n*(D+n),D+1)
            assert f/total==Q(n*D,D+n-1)
            count+=1
    print('Exact cycle normalization, square sum, and singleton means:',count)
    for r in range(3,10):
        for d in range(2,10):
            A=alpha(d,r)
            var=Q(sum((x[0]-x[1])**2 for x in A),2*len(A))
            assert var==Q(d*(d+r),r*(r+1))
    print('Symmetric power covariance tests:',49)


if __name__=='__main__':
    finite()
    moments()

