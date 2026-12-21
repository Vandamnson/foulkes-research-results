"""Integer arithmetic for the finite theorem and the scales in Section 11."""
from fractions import Fraction as Q
from math import comb

def constants(L,g,l):
    H=g+L*(L+1)
    R=(L+1)*H
    D=(L+1)**2
    J=2*L*(L+1)
    N=(D+2*L)*R+D*J
    A=L*H+(l-1)*(N+l)
    C=N+l+L
    return H,R,D,J,N,A,C,C+A

def family(r):
    L=g=r
    l=1
    H,R,D,J,N,A,C,F=constants(L,g,l)
    t0=2*r*r+4*r
    w=t0+F+r*r
    a=8*r*w
    b=a+g
    for t,q in [(t0,a-4*w),(a//4,2*w)]:
        k=a+r-t-F-r*r
        u=a*q//2+4*r
        d=b-t
        h=a-r
        first= a*b-(h-1)*t-u
        second=t+u
        assert first>=second>t>0 and first+second+(h-2)*t==a*b
        assert t%2==q%2==a%2==0 and t+q+4*r<=b and q>0 and r+1<a//2
        assert a>=36*L and L*g<=a and a-L>=D+2*L and k+l-1<=a-L
        assert d>=k+F and t>=g+2*L*(L+1)
        # j -> (j-L)t-j^2 is concave, so test the two endpoints.
        assert all((j-L)*t>j*j for j in [L+1,min(a,L+g)])
        assert a//2<k<=a-r
        assert u+L*L<k*(d-C)-comb(k,2)
        assert L*L<l*(d-k-F+1)
        # At any earlier admissible cut t'<a, the Taylor threshold
        # is bounded above by (a+1)^2/(2D'), D'>=2*r*(r+1)+r.
        assert (second-a)*2*(2*r*(r+1)+r)>(a+1)**2
        if r in {2,5,10,50}:
            print(r,a,b,t,q,first,second,k,N,flush=True)

def degrees(L,g,l):
    H,R,D,J,N,A,C,F=constants(L,g,l)
    assert max(L*H,2*L*L*g)<N
    for p in range(1,L+1):
        m=(p+1)**3
        s=g+p-1
        assert p*m+g<=N and 2*p*m<=N and s<=H
        assert (2*p+(p+1)**2-1)*(R-1)+(2*p*(p+1)-1)*(p+1)**2<N
        assert (p+1)*(g+p*(p+1))<=R
        assert p*s+(l-1)*(N+l)<=A
        assert N+p<=C and g+p*m<=C

def exponents():
    # All limiting margins below must be strictly positive.
    vals={
        "room in missing-row exponent": 5-Q(200,49)-Q(9,10),
        "room in transverse prefix": Q(17,4)-Q(200,49),
        "log saving in l L^5": 5*Q(9,10)-Q(17,4),
        "large median and second row": 820-Q(40000,49),
        "common receiver cost": 380-3*88,
        "second row below common receiver scope":400-380,
    }
    for key,x in vals.items():
        assert x>0
        print(key,str(x))

def main():
    print("r a b t q first second k N")
    for r in range(2,10001):
        family(r)
    print("finite examples",2*9999)
    total=0
    for L in range(1,51):
        for g in (1,2,7,23,100,9999):
            for l in (1,3,19,2000):
                degrees(L,g,l)
                total+=L
    print("degree checks",total)
    exponents()
    print("All checks passed.")

if __name__=="__main__":
    main()
