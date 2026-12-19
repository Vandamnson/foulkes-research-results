"""Integer or rational arithmetic for parameter margins and the strict family."""
from fractions import Fraction as F
from math import isqrt
from random import Random


def root3(n):
    l=0
    u=1 << ((n.bit_length()+2)//3)
    while l+1<u:
        m=(l+u)//2
        if m**3>=n:
            u=m
        else:
            l=m
    assert (u-1)**3<n<=u**3
    return u


def check(a,m):
    assert a<m and 10**18*m*m<=a**3
    R=root3(a*m)
    N=a//1000
    H=a//100
    M=isqrt(a-1)+1
    c=N//4
    E=a**3//10**18
    P=E//(c+1)**2
    assert (100**2)*a<R**2 and 500000*R<=a
    assert 2*m<=a*R and 2*(3*M+1)<R
    assert isqrt(a*E)+m<=a*c
    assert 10**9*E<=8*N**3 and 1000*P<N
    assert m+R*N+2*N*20*R<a*R
    assert 2*N+1<=H and 5*N+2<H
    p=a//2
    assert 2*H*(2*H+1)<(p-2*H)*(p-1-2*H)
    assert 4*m<R*R
    assert 4*((m+2*R)*N+2*m*R)<R*R*(R-1)
    # Endpoint counts for the two opposite split intervals.
    f=(N+6)//7
    assert f>=2*P and N+1-f>c
    assert min(N-2*c,N+2-2*f-P,a+3-2*f-2*P)*2>=N
    assert N>=4*(2*P+1)
    assert 10*(c+1-P)*(N-c-1-P)>N*N
    eps=F(160*E,N**3)
    assert eps/(1-eps)<=F(1,10**5)


def main():
    rng=Random(5915)
    k=0
    for exp in range(18,142):
        for shift in (100,99999,10**exp//3,10**exp-1):
            a=10**exp+shift
            top=isqrt(a**3//10**18)
            for m in (a+1,top,rng.randint(a+1,top)):
                check(a,m)
                k+=1
    assert (1+F(1,10**5))/(1+F(1,103))+F(1,10**5)<F(200,201)
    # log(10)<3 suffices for the constant in Section 1.
    assert 2*10**4*(60*3)**2<10**10
    print("parameter combinations",k)
    for n in (1,10**8,10**10,10**20):
        a=10**24*n**4
        q=2*10**4*n**4
        b=m=2*a
        d=q*b
        E=q*b*b
        R=root3(a*m)
        assert a>q and b%2==0 and a*b-d>=b
        assert 100*E>(q+1)**3
        assert F(d,a*a)==F(4,10**20) and F(E,a**3)==F(8,10**20)
        check(a,m)
        if n>=10**10:
            assert d>=a*R
        print("family n",n,"area threshold met",d>=a*R,"old height test",100*E<=(q+1)**3)


if __name__=="__main__":
    main()
