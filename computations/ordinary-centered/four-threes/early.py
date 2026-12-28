"""Interpolation for the first two site counts, and the penultimate coefficient."""
import sys
from window import K
sys.path.insert(0,"../four-twos")
from hooks import V,sign,certify
from binary import *

def first(r):
    A=prod(B(r-2),G(3,r-3))
    L=add(prod(B(r-1),B(r+1),B(r+2)),prod(B(r),B(r-2),B(r-2)))
    H=add(prod(B(r),B(r)),prod(B(r-1),B(r-3)))
    return {2:A,1:L,0:H,-1:(),-2:B(-1)}

def second(r,h):
    M=r+2
    N=M+1
    K1=add(prod(B(2),E(N+2,h+2)),prod(B(2*N+2-2*h),E(N,h)),-1)
    A=mul(B(5-2*r-(3-h)*3),E(M,h)) if h>=0 else ()
    return mul(B((-1)**(3-h)),add(K1,A))

def last(r,J):
    a=V(r,r-2-J)
    if J==2:return add(a,prod(B(2),B(3),G(3,r-4)),-1)
    return a

def same(a,b,*tag):
    assert not any(add(a,b,-1)),(tag,hw(add(a,b,-1)))

def test():
    for r in range(2,19):
        N=r+3
        terms=first(r)
        for u in range(5):
            c=N-2+u
            P=add(K(N,c,1),prod(B(c+1),B(r),G(N-1,c-N)),-1)
            same(P,combine((mul(V,G(N,u-2+h)),1) for h,V in terms.items()),r,c)
        same(second(r,1),add(mul(B(2),G(3,r-2)),B(r),-1),r)
        same(second(r,-1),mul(B(2),B(N+2)),r)
        same(second(r,-2),B(-2),r)
    print("17 interpolation points, five binary degrees and three relation identities")
    for r in range(2,65):
        X=first(r)
        check(X[2])
        assert sign(add(X[1],B(r),-1))>=0
        W=add(last(r,2),second(r,1))
        if r==2:assert not any(W)
        else:
            assert sign(add(W,prod(B(2),B(r+3)),-1))>=0
    for J in (2,3,4):
        print("site offset",J,"sign checks",certify(lambda r:sign(last(r,J)),3,2))

def small():
    V6=combine((B(k+1),m) for k,m in ((9,1),(5,2),(3,2),(1,1)))
    check(mul(V6,add(B(5),B(1),-1)))
    for m in range(1,45):
        for x in range((m+1)//2):
            y=m-x
            check(mul(B(2),T(1,x,y)))
            check(mul(V6,T(2,x,y)))
            check(add(mul(V6,D(6,x,y,2)),prod(B(2),B(5),D(6,x,y,1)),-1))
    print("six-site comparison and exterior coefficients through total offset 44")

if __name__=="__main__":
    test()
    small()
