"""Arithmetic checks for the early receiver version of the marked transfer."""
from fractions import Fraction
from math import comb

def test(a, b, B, height, q, qcount, w, wcount, L, l, improved):
    g=b-a
    t=g+2*L*(L+1)
    H=g+L*(L+1)
    R=(L+1)*H
    D=(L+1)**2
    N=(D+2*L)*R + D*(t-g)
    C=N+l+L
    F=C+L*H+(l-1)*(N+(0 if improved else l))
    assert a>=36*L and L*g<=a and a-L >= D+2*L
    assert height==qcount+wcount+2>=a-L and w>=t
    assert b%2==q%2==w%2==B%2==0
    A=a*b-B-q*qcount-w*wcount
    assert A%2==0 and A>=B>=q>=w
    def deficits(r):
        j=min(qcount,r)
        h=min(wcount,r-j)
        return j*(b-q)+h*(b-w)+(r-j-h)*(b-t)
    m=(deficits(l)-L**2+l-1)//l-F
    if m <1:
        return (m, None, None)
    assert b-t>=m+F and a-L>=m+l-1
    P=(B-t)+(m-1)*(b-t)-deficits(m-1)
    Q=l*(b-t)-deficits(l)
    M1=m*(b-t-C)-comb(m,2)-L**2-P
    M2=l*(b-t-m-F+1)-L**2-Q
    assert M1==deficits(m-1)-m*C-comb(m,2)-(B-b+L**2)
    assert M2>0
    return (m,M1,M2)

a=10001
base=(a,a+1,20002,a-1,10000,1,9682,9997,1,2)
assert test(*base,False)==(49,1170,1)
assert test(*base,True)==(51,1601,1)
print("Small example", test(*base,False), test(*base,True))
minimum=Fraction(1)
for u in range(1000,5801,2):
    a=u**10+1
    b=a+1
    base=(a,b,b+u**10,a-1,a-1,u**4-1,b-2*u**5,a-u**4-2,1,4*u**4)
    m,p,q=test(*base,True)
    assert p>0 and q>0
    assert test(*base,False)[0]<=0
    assert 2*u**5+Fraction(2*b,u**4)<u**4*(u**4-1)
    assert u**10+2*u**5-Fraction((2*u**5-2)**2,12)>0
    assert u**10-2*u**5*(a-2)-(a-1)+3*(a-1)*a-b>0
    minimum=min(minimum,Fraction(p,u**10))
print("Separated family, 2401 even parameters u=1000..5800")
print("Minimum scaled first margin",minimum)
