"""Rational bounds for the central integral and short-index comparison."""
from fractions import Fraction as F
from math import factorial,comb
from thin import CONSTANTS
assert __debug__

def integral():
    # sinc(x) >= exp(-x^2/6-x^4/120) on 0<=x<=9/5.
    # Lower bound by truncating sine, upper bound by truncating exp.
    coeff=[F((-1)**i,factorial(2*i+1)) if i<=3 else F(0) for i in range(9)]
    for i in range(5):
        for j in range(i+1):
            coeff[i+j]-=F((-1)**i*comb(i,j),factorial(i)*6**(i-j)*120**j)
    B=F(9,5)**2
    assert coeff[:2]==[0,0]
    # Bernstein change x^2=B*u/(1+u).
    for i in range(9):
        assert sum(coeff[j]*B**j*comb(8-j,i-j) for j in range(i+1))>=0
    # Lower bound for integral of z^2 exp(-z^2/6-z^4/720) up to 5.
    result=F(0)
    for i in range(22):
        for j in range(i+1):
            m=3+2*(i+j)
            result+=F((-1)**i*comb(i,j)*5**m,m*factorial(i)*6**(i-j)*720**j)
    assert result*F(999,1000)>F(11,2)
    # Gaussian integrals of z^2 and z^4.
    assert F(22,7)*6**3/16<F(652,100)**2
    assert F(652,100)*9<F(588,10)
    assert F(111,110)**3/9<F(34,100)**2
    assert F(652,100)+F(34,100)<F(69,10)
    for w,rho in ((F(1,2),F(1,5)),(F(1,10),F(1,3))):
        reserve=F(11,2)-F(294,10)/16
        target=F(34,100)+rho*F(69,10)+F(22,7)/16
        assert reserve**2>target**2*(1+w)**3
    print("sinc, principal arc, upper bounds and reserves verified")

def thin():
    for n in range(5,9):
        a,b,c=CONSTANTS[n]
        values=[]
        for t in range(1,65):
            D=max(111-n,2*t+1)
            E=comb(n+t,n-2)
            rho=F((n+t)*(t+2),E)
            sig=F((t+1)*(t+3),E)
            v=F((n-2)*(t+2)*(n+t+1),3)
            w=F((t+1)**2+(t+3)**2-2,3)
            h=2*t+4
            low=a-b*(h*h+v)/(n+D+t)**2-c*rho
            if t<=3:
                extra=a-b*(h*h+w)/(n+D-2)**2
                assert extra>0
                low+=sig*F(D-1,n+D-1)*extra
            assert low>1,(n,t,low)
            values.append(low)
        # From t=65, tau<=7/10 and rho is decreasing.
        def surplus(t):
            return F(7,10)*(n+3*t+1)**2-(2*t+4)**2-F((n-2)*(t+2)*(n+t+1),3)
        assert min(surplus(65),surplus(66)-surplus(65),
                   surplus(67)-2*surplus(66)+surplus(65))>=0
        assert a-b*F(7,10)-c*F((n+65)*67,comb(n+65,n-2))>1
        print("index",n,"hundredths through t=64 exceed",min(values).numerator//min(values).denominator)

if __name__=="__main__":
    integral()
    thin()
