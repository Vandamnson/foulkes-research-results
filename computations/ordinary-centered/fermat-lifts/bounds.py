"""Arithmetic checks for the uniform estimates and two example sequences."""
from fractions import Fraction as Q
from math import factorial, comb, isqrt


def g(d):
    return comb(2*d-1,d)


def ceilings(j):
    ell = (j-1).bit_length()
    f = j//32
    assert ell<=j//16 and 2+5*ell<=j and ell+2*f<=j//4
    assert 64*f >= j and f+ell<j
    assert Q(j-1,4*(j-2))<Q(".26")
    assert Q(j-f,2*j-f-1)>Q(".49")
    assert Q(49-25,75)>Q(".3")
    assert Q(".3")*comb(j+2,3) >= j*j
    t0 = j*(j-1)*(j+1)
    assert 4*j**4 >= 2*j*t0 + 2*j
    assert (3*j+1)*(4*j+1)<=20*j*j
    assert 2**(j-1)>=(10**5*j)**2


def endpoints():
    # Bounds on e by the series with geometric tail.
    low,high = Q("2.718"),Q("2.719")
    partial = sum(Q(1,factorial(i)) for i in range(10))
    assert low<partial and partial+Q(11,10*factorial(10))<high
    assert high**3 < 2**5   # log 2 > 3/5
    y = 1200
    assert low**y > 10**8*(3*high**280*y)**4
    assert low**(y//4)>40000*y
    assert low**(y//2)>8*high**280*y*y
    assert low**y > (200*128**3)**2*4**127
    assert low**y > (500*128**3)**3 and 4*128**3<10**7
    assert 2*Q(200,32**2) < Q(1,2)
    assert Q(2,1)/Q(".99") < Q(3,2)**2
    assert Q(1,99) < Q(3,5)/50
    # Worst-case costs as fractions of b, d>=128, b>=10^8 d^4.
    d = 128
    cost = (Q(129,10**5)+Q(3*d+64*d*d+2+4*d**4,10**8*d**4)
            +Q(6,10**4*d)+Q(6,10**5))
    assert cost < Q(".01")
    print("log endpoint",y,"upper bound on fraction of sites lost",cost)


def finite(s,d,b,w,j):
    assert j in [s,d] and j>=128
    assert g(s)<=b and b>=10**8*d**4 and 10**5*w<=b
    a = b-(d-s)
    n = a if s==j else b
    r = g(j)
    x = 9*j*j*b*(r+b)
    u = isqrt((x-1)//r)+1
    assert (u-1)**2*r < x <= u*u*r
    D = 32*(d*d+w)+u
    t = 2*D+4*j**4
    N = n-(65*w+2*j)-t
    assert N*100>=99*b
    assert (10**4*j*j)**2<=b and (10**4*j*j)<=r
    assert 4*(j*(b+s)+1)**2<=b**6


def family(s,squared):
    b = 4**(s*s if squared else s)
    d,a,c = s+1,b-1,b+s
    m = b//(10**8*s)
    assert s%2==0 and a>=3*s and m>0 and c-m>0 and c%2==0
    assert s*(c+m+d)+(a-3*s)*c+s*(c-m)==a*b
    w = s*(2*m+d)
    assert 10**7*w<=b and 2*g(s)<=b and 4*s*s*10**8<=b
    assert 10**8*w>b and 10000*w*w>b
    if s>=256:
        assert 4*d**3*w>b
    assert s*(c+m+d-a)+(a-3*s)*d+s*abs(d-m)+d*a <= 4*d*b
    assert max(c+m+d-a,abs(d-m),a)<=b
    assert comb(2*s-2,s-1)*3>=10*s
    for j in [s,d]:
        finite(s,d,b,w,j)
    print(s,'s^2' if squared else 's', b.bit_length(),w*10**10//b,4*d**3*w//b)


if __name__=="__main__":
    endpoints()
    for j in range(128,4097):
        ceilings(j)
    print("integer thresholds through rank 4096 passed")
    for s in [128,129,255,256,1024]:
        for d in [s+1,2*s,4*s]:
            for b in [g(s),2*g(s),g(d),g(d)**2]:
                for j in [s,d]:
                    finite(s,d,b,b//10**5,j)
    print("120 finite site budgets passed")
    print("s log4(b) bits floor(10^10 w/b) floor(4d^3 w/b)")
    for s in [128,132,160,256,512]:
        for choice in [False,True]:
            family(s,choice)
