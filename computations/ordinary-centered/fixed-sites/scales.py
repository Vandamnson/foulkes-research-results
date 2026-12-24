"""Check examples and grouping with exact integers and high-precision logarithms."""
from decimal import Decimal as R,localcontext
from math import isqrt
assert __debug__


def root(n,k):
    lo=0
    hi=1<<((n.bit_length()+k-1)//k)
    while hi-lo>1:
        m=(lo+hi)//2
        if m**k<=n:
            lo=m
        else:
            hi=m
    assert lo**k<=n<(lo+1)**k
    return lo


def ceildiv(m,n):
    return (m+n-1)//n


def run(t,k,stair):
    a=2**t
    gap=root(a**3,4)
    b=a+gap
    with localcontext() as ctx:
        ctx.prec=t+20
        log=R(a).ln()
        B=int(R(a*a)/log**2)
        h=isqrt(a)
        w=int((a*log.ln()).sqrt())
        r=0 if k==1 else 2*root(a**2,5)
        l=0 if k==1 else root(a**3,5)
        q=0 if k==1 else 4*a
        extra=(h-1)*h//2 if stair else 0
        D=w*h+extra+l*r//2
        side=max(h,w+(h-1 if stair else 0),l,r//2)
        tail=B+q+(a-3)*r+w*h+extra-l*r//2
        assert a*a-tail>=B and h+l<=a-3
        assert (q if k==2 else B)>=r+w+(h-1 if stair else 0)
        assert D-h-l>0 and (not r or B>q>r and r%2==0)
        W=root((B-r)*((q-r) if k==2 else 1),k+1)
        V=max(root(B*(q if k==2 else 1),k+1),int(R(a)/((log**2).ln()/(k+1)).exp()))
        assert 0<W<=V<a
        if r:
            groups=ceildiv(gap*V,a*r)
            assert (groups*r-r)*a<gap*V<=groups*r*a
            assert ceildiv(gap,groups)*V<=r*a+V
            assert a+groups-3==h+(a-3-h-l)+l+groups
        else:
            groups=gap
        assert 1<=groups<=gap
        # m exp(m/(k+1))=D/W with the integer approximation to W.
        with localcontext() as small:
            small.prec=52
            lo=R(0)
            hi=R(D)/W
            for _ in range(155):
                m=(lo+hi)/2
                if m*(m/(k+1)).exp()<R(D)/W:
                    lo=m
                else:
                    hi=m
            N=R(D)/m
            J=V+D/(1+(1+R(D)/V).ln())**3
            assert abs((N/W)**(k+1)/m.exp()-1)<R("1e-35")
            return (R(D)/a,R(D)/a/(R(a)/V).ln(),side/J,N/a,side*(1+m)**2/N,
                    R(D-h-l)/V,R(groups*r)/V)


if __name__=="__main__":
    for k,stair in [(1,False),(1,True),(2,False)]:
        print("k",k,"staircase",stair)
        print("log2(a) D/a D/(a log(a/V)) side/J N/a side(1+m)^2/N (D-h-l)/V added/V")
        for t in (64,128,256,512,1024,2048):
            print(t,*[format(x,'.6g') for x in run(t,k,stair)])
