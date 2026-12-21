"""Test the finite area reductions at the boundary and near twice the degree."""
from fractions import Fraction as Q
from math import comb
from schedule import c
assert __debug__


def verify(L,a,z,D,near):
    g=a-z
    if near:
        assert D==16*L*5**L and a>=4*L*D
        H=g*Q(L,L+1)
        # F(1+1/L)^L is rational. Check 8 L R^L < D by bounding
        # F from above by a rational number.
        # Use the log R tangent from the proof for the universal estimate.
        rho=Q(L+1,L)
        entropy=(1+rho)**(2*L+1)/rho**(L+1)
        # Pick the smallest multiple of 1/(16L) above F. Its Lth
        # power and the final test are both computed exactly.
        lo=0
        hi=128*L
        while hi-lo>1:
            mid=(lo+hi)//2
            if Q(mid,16*L)**L>=entropy:
                hi=mid
            else:
                lo=mid
        assert Q(lo,16*L)**L<entropy<=Q(hi,16*L)**L
        assert 8*L*(1+Q(hi,16*L))**L<D
    else:
        H=g
        assert D==8*L*5**L and z>=D+2*L
    assert a>=max(16*L**3*(4*L+1),4*D,D+H+2*L)
    assert 1<=g<a and z>=2*(3*c(L)+L)
    t=g+2*c(L)
    d=a-2*c(L)
    k=a-t-c(L)+1-L
    h,r=divmod(d,D)
    assert 1<=t<a and 1<=k<=a-L and 1<=h<=a-L
    assert g<=a-L and min(t-(L+1)**2,g*t-(L+g)**2)>0
    assert 2*k>=z and k*k-comb(k,2)>=Q(z*z,8)
    assert 8*d>=7*a and D*4<=a
    second=h*(d+1)-D*comb(h+1,2)
    assert 2*D*second==d*(d-D)+2*D*h+r*(D-r)
    assert second>=Q(a*a,4*D)


if __name__=="__main__":
    count=0
    for L in range(2,65):
        for near in (True,False):
            D=(16 if near else 8)*L*5**L
            lower=max(16*L**3*(4*L+1),4*D*(L if near else 1))
            for k in [0,1,2*c(L)-1,2*c(L),2*c(L)+1,D-1,2*D+17]:
                a=lower+k
                limit=2*(3*c(L)+L) if near else D+2*L
                for z in sorted({limit,limit+1,a//2,a-2,a-1}):
                    verify(L,a,z,D,near)
                    count+=1
    print("area and prefix settings",count)
