"""The paired alternating sum at a change of direction and on both sides."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from math import comb, isqrt
assert __debug__


def at_one(a,g,d):
    # b=a+1, exterior occupied factor wedge^d U_(f-2).
    b=a+1
    def orientation(f,n):
        top=min(f,n-d)
        F=n-d
        B=comb(f,top)*comb(f+F-top,f)
        C=0
        for i in range(top,g-1,-1):
            C+=(-1)**(i-g)*(i-g+1)*B
            if i!=g:
                B,r=divmod(B*i*(f+F-i+1),(f-i+1)*(F-i+1))
                assert r==0
        assert B==comb(f,g)*comb(f+F-g,f)
        return B*comb(f-1,d),C*comb(f-1,d)
    T,U=orientation(a,b)
    S,V=orientation(b,a)
    gain=Q(T-S,T)
    ratio=Q(U-V,T-S)
    rho=Q((a-g)*(b-d-g),(g+1)*(a+b-d-g))
    rem=Q(1)
    for i in range(1,d+1):
        l=a-d-g+i
        r=a-i
        rem*=1-Q(r-l,(l+1)*r)
    assert 0<gain==1-rem
    assert abs(ratio-1/(1+rho)**2)<Q(100,a)
    return float(gain),float(ratio)


def thin(n,prec):
    # a=n^2, h=g=n, d=2 and q^g=1/2. Use the forward sum.
    # The paired factor stays in factored form at tiny real gains.
    with localcontext() as c:
        c.prec=prec
        c.Emin=-5000000
        a=n*n
        b=a+1
        d=2
        g=n
        q=D(2)**(-D(1)/n)
        def u(r):
            return 1-q**r
        def gain(j):
            D0=a-d-j
            if D0<0:
                return D(1)
            x,y=[q**(D0+i)*u(1)*u(a-i-D0-i)/(u(D0+i+1)*u(a-i))
                 for i in (1,2)]
            return x+y-x*y
        start=gain(g)
        ratio=D(0)
        B=D(1)
        for j in range(g,min(a,b-d)+1):
            l=j-g
            ratio+=(-1)**l*B*u(l+1)/u(1)*gain(j)/start
            # [l+1] contributes q^(-l/2). Combine its successive
            # monomials with the ratio for the two rectangles.
            B*=q**j*u(a-j)*u(b-d-j)/(u(j+1)*u(a+b-d-j))
        assert 0<start<q**(a-3*n)
        assert abs(ratio-D("0.25"))<D(2)/n
        return start,ratio


if __name__=="__main__":
    for a in (100,400,1600,6400):
        g=a-isqrt(a*a//2)
        for d in (1,2,5):
            vals=[at_one(a,i,d) for i in (a//6,g,a//2)]
            print("Exact before rounding. a d",a,d,"central gain %.8g"%vals[1][0],
                  "paired factors",*(f"{x[1]:.8f}" for x in vals))
    for n in (16,32,64,128,256):
        s,x=thin(n,48)
        t,y=thin(n,78)
        assert abs(s/t-1)<D("1e-36") and abs(x-y)<D("1e-36")
        print("Approximate. n",n,"gain %.8g"%float(s),"paired factor %.10f"%float(x))
