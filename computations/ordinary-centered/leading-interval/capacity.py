"""Finite supporting prices and the rank-four example in Section 6."""
from itertools import product
from fractions import Fraction as Q
from math import isqrt, prod
assert __debug__


def dot(p,v):
    return sum(x*y for x,y in zip(p,v))


def small():
    checks=zero=extra=0
    for axes in ((6,2),(11,4),(8,4,4),(9,5,2),(14,7,3,2),(10,5,5,3)):
        price=tuple(Q(1,h) for h in axes)
        chosen=[v for v in product(*(range(d) for d in axes)) if dot(price,v)<1]
        budgets=tuple(map(sum,zip(*chosen)))
        assert dot(price,budgets)+sum(1-dot(price,v) for v in chosen)==len(chosen)
        assert tuple(sorted(budgets,reverse=True))==budgets
        for mult in product((Q(3,4),Q(1),Q(3,2)),repeat=len(axes)):
            p=tuple(x*y for x,y in zip(price,mult))
            # The chosen points alone already suffice in the dual bound.
            bound=dot(p,budgets)+sum(max(0,1-dot(p,v)) for v in chosen)
            assert bound>=len(chosen)
            checks+=1
            zero+=bound==len(chosen)
        for j in range(1,len(axes)+1):
            # (7), verified after taking integer powers.
            from math import factorial
            assert len(chosen)**(j+1)*factorial(j+1)>=(j+1)**(j+1)*prod(budgets[:j])
            extra+=1
    print("price comparisons",checks,"equal on restricted sum",zero)
    print("prefix products",extra)


def family(T):
    # v/H+(i+j)/T < 1, where H is divisible by T.
    H=T*2**T
    n=B=q=0
    for u in range(T):
        l=H*(T-u)//T
        n+=l*(u+1)
        B+=l*(l-1)//2*(u+1)
        q+=l*u*(u+1)//2
    a=4*n
    # Take an exact integral lower partition with 2n extra boxes at width w.
    w=isqrt(n)
    full,rem=divmod(2*n,w)
    # height 3n, remaining nonzero rows through height 3n use length one.
    ones=3*n-4-full-int(bool(rem))
    D=full*w+rem+(a-3*n)
    A=a*(a+1)-(B+a)-2*q-(2*n+3*n-4)
    assert A>=B+a>=q>=1+w and ones>=0 and a-D==n
    # For the original budgets equality in the distinct-site inequality holds.
    # Add a to B. The same price gives the exact upper certificate n+a/H.
    assert Q(a,H*n)==Q(4,H)
    return n,w,H


if __name__=="__main__":
    small()
    for T in (4,8,12,20,30,60,100):
        n,w,H=family(T)
        print("T",T,"n",n,"width increment",w,"relative excess at most",Q(4,H))
