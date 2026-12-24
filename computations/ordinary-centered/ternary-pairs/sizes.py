"""Sizes of the examples with growing degree and of a family with rho tending to zero."""
from decimal import Decimal, localcontext
from math import isqrt
assert __debug__


def cube_root(n):
    lo,hi=0,1<<((n.bit_length()+2)//3)
    while hi-lo>1:
        mid=(hi+lo)//2
        if mid**3<=n:
            lo=mid
        else:
            hi=mid
    return lo


def ceilquot(p,q):
    return (p+q-1)//q


def sample(n,kind):
    a=2**n
    r=2*cube_root(a)+1
    g=isqrt(isqrt(a**3))
    b=a+g
    with localcontext() as ctx:
        ctx.prec=2*n+36
        l=Decimal(a).ln()
        M=int(a*a/l)
        Q=int(a*l)
        k=a//2
        m=int(a/l)
        if kind=='uneven':
            M=int(a*a/(l*l))
            Q=4*a
            w=cube_root(M*Q)
            k=a-w
            m=int(w/l)
        if kind=='small rho':
            Q=int(a*l*l)
    B,q=M+r,Q+r
    N=a-k-m
    J=ceilquot(g*N,a*r)
    assert 1<=J<=g and J*r<=r+g*N//a and ceilquot(g,J)*N<=N+a*r
    assert 0<m<k<=a-3 and M>Q>2
    for sign in (1,-1):
        groups=[(r+2*sign,m),(r+sign,k-m),(r,a-3-k)]
        tail=B+q+sum(t*f for t,f in groups)
        assert a*a-tail>B and q>max(t for t,f in groups)
        assert sum(f*min(abs(r-t),abs(r+sign-t)) for t,f in groups)==m
        for v,cost in ((r,k+m),(r+sign,a-3-k+m)):
            assert sum(f*abs(t-v) for t,f in groups)==cost
        h=int(sign<0)
        D=m+J*(r-h)
        K=k+J*h
        assert a+J-K-D==N-J*(r-1)>0
    return (N/a,N**3/(M*Q),m/N,(m+J*r)/N,(N-J*(r-1))/N)


def main():
    for kind in ('balanced','uneven','small rho'):
        print(kind)
        print("log2(a) N/a rho m/N (m+Jr)/N final_N/N")
        for n in (48,96,192,384,768,1536):
            print(n,*(f"{w:.8g}" for w in sample(n,kind)))


if __name__=='__main__':
    main()
