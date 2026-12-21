"""A nonlinear two-row example by direct Schur extraction, including ties."""
from fractions import Fraction
from math import perm, factorial
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"absolute-rows"))
from classes import character


def table(a,I,J,exact=False):
    # Q_ij = i! j! [x^i y^j] exp(x+y+(x^3+y^3)/a^2+(x^2+y^2)^2/a^3).
    # Apply the Euler derivative to each total degree.
    one=Fraction(1) if exact else 1.
    weights=[(1,0,one),(0,1,one),(3,0,one/a**2),(0,3,one/a**2),
             (4,0,one/a**3),(2,2,2*one/a**3),(0,4,one/a**3)]
    q=[[0]*(J+1) for _ in range(I+2)]
    q[0][0]=one
    for i in range(I+2):
        for j in range(J+1):
            if i+j:
                q[i][j]=sum((b+c)*w*perm(i,b)*perm(j,c)*q[i-b][j-c]
                             for b,c,w in weights if b<=i and c<=j)/(i+j)

    def extract(i,j,mark=0):
        def coeff(r,s):
            if s<0:
                return 0
            if not mark:
                return q[r][s]
            return ((perm(r,mark)*q[r-mark][s] if r>=mark else 0)+
                    (perm(s,mark)*q[r][s-mark] if s>=mark else 0))
        # Divide the alternating coefficient by f^(i,j)/(i+j)! .
        return ((i+1)*coeff(i,j)-j*coeff(i+1,j-1))/(i+1-j)
    return extract


def check():
    count=0
    for a in (5,13):
        get=table(a,8,8,True)
        for i in range(1,9):
            for j in range(1,min(i,9-i)+1):
                for mark in (0,2,3,4):
                    coeff=0
                    rest=i+j-mark
                    for v in range(rest//4+1):
                        for u in range((rest-4*v)//3+1):
                            h=rest-4*v-3*u
                            rho=(3,)*u+(2,)*(2*v)+(1,)*h
                            if mark:
                                rho=(mark,)+rho
                            coeff+=Fraction(character((i,j),rho),
                                factorial(h)*factorial(u)*factorial(v)*a**(2*u+3*v))
                    dim=character((i,j),(1,)*(i+j))
                    assert get(i,j,mark)==coeff*factorial(i+j)/dim
                    count+=1
    print("Unmarked and marked coefficients by exact character expansion",count)


def large(b,c):
    x,y=b/100.,c/100.
    r,s=x,y
    for _ in range(80):
        V=r**2+s**2
        r,s=x/(1+3*r*r+4*r*V),y/(1+3*s*s+4*s*V)
    assert abs(r+3*r**3+4*r*r*(r*r+s*s)-x)<1.e-14
    assert abs(s+3*s**3+4*s*s*(r*r+s*s)-y)<1.e-14
    limits=[s/y,r*r+s*s,r**3+s**3]
    if b>c:
        limits.append(r/x)
    print("Rows %.2f and %.2f times a"%(x,y))
    print("a   lower deletion   marked 2   marked 3"+("   upper deletion" if b>c else ""))
    for a in (100,200,400,800,1600,3200,6400):
        i,j=b*a//100,c*a//100
        get=table(a,i,j)
        denom=get(i,j)
        vals=[get(i,j-1)/denom,get(i,j,2)/denom/a**2,get(i,j,3)/denom/a**3]
        if i>j:
            vals.append(get(i-1,j)/denom)
        print(a,*(("%.9f"%value) for value in vals))
        err=max(abs(u-v) for u,v in zip(limits,vals))
        if a>100:
            assert err<.6*err0
        err0=err
    print("Limits",*(("%.9f"%value) for value in limits))
    assert err<5.e-4


if __name__=="__main__":
    check()
    large(13,8)
    large(12,12)
