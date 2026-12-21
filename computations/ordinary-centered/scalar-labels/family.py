"""Rational checks for the uniform constants and the layouts in Section 8."""
from fractions import Fraction as F
from math import factorial


def exp_lower(x, stop=30):
    return sum(F(x)**k/factorial(k) for k in range(stop+1))


def exp_upper(x, stop=30):
    assert 0 < x < stop+2
    return exp_lower(x,stop)+F(x)**(stop+1)/factorial(stop+1)/(1-F(x)/(stop+2))


def uniform():
    # g >= log(2h), 1 <= g <= h, a >= 10^6 h^4, h >= 1.
    tiny=F(1,10**6)
    assert exp_lower(1)>2
    assert 4096*tiny+F(2,100)<F(1,8)
    assert 4*4096*tiny < F(17,1000)
    assert 1-4*F(4,100)==F(84,100)
    assert 1-F(37,40)**2>F(1,8)
    assert exp_upper(F(4,100))<F(25,24)
    assert exp_lower(6)>400 and exp_lower(F(284,100))>17
    assert (1+6+2*F(284,100))/400-F(4,100)<-F(8,1000)
    assert 64*(1-2*tiny)/(1+64*tiny)>63
    # e^(-63g) <= (2h)^(-63), and j>=5000, n>=2*10^6.
    assert (80000*tiny+F(400,2**63))*exp_upper(2)<F(6,10)
    assert exp_lower(1)>2 and F(1,2**3)+F(6,10)**5<F(1,2)
    assert F(4096)*(1-2*tiny)/(2+4096*tiny)>2040
    assert exp_lower(F(11,2))>200
    assert tiny+2*(F(11,2)+1)+F(3,2)<16
    assert 2040-16>2000
    # w + 2 ceil((m-w)/a) < b.
    assert 4096*tiny+F(1,2)+2*tiny<2
    print("Uniform constants for h>=1 checked with rational Taylor bounds.")


def value(h):
    g=1
    while exp_upper(g)<2*h:
        g+=1
    assert exp_lower(g)>2*h
    return g


def check(a,h):
    assert a%(200*h)==0 and a>=10**6*h**4
    g=value(h)
    assert 1<=g<=h
    n,r=2*a,a//(4*h)
    b=n+2*r
    m,w=a*a//(4*h),4096*g
    p=(a-2)*w
    d,L,j=a//8,a//(100*h),a//(200*h)
    assert 2*m+p<a*b and m>w and not m%2 and r*a==m
    assert w+2*L<=d<a and L==2*j
    assert 1000*p<=17*m and 2*n*L*100==16*m
    for u in (0,n*(2*L-2),n*2*L):
        M=m-u
        z,t=divmod(M//2,2*r)
        assert d<2*z and 2*z+2<=a and M>=p
        assert 2*z*(2*r-t)+(2*z+2)*t==M
    assert w+2*((m-w+a-1)//a)<b
    assert (a-2)*64*g>=63*g*(a+64*g)
    assert (a-2)*4096*g>2040*g*(2*a+4096*g)
    assert j>=5000 and n==j*400*h
    return n,b,m,w,j


if __name__=="__main__":
    uniform()
    count=0
    for h in list(range(1,101))+[200,1000,10000,100000]:
        for extra in (0,1,42,1234567):
            a=10**6*h**4+200*h*extra
            out=check(a,h)
            if not extra and h in (1,10,100,1000):
                print("h =",h,"  (n,b_min,m,w,j) =",out)
            count+=1
    print("Integer layouts:",count)
