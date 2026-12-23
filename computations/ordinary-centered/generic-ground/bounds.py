"""Integer margins for the finite comparison and the two families of cutoffs."""
from math import comb, factorial, isqrt
from fractions import Fraction as Q


def g(d):
    return comb(2*d-1,d)


def test(s,d,b,w):
    r = g(d)
    c = b+s
    B = (2*d+2)*w
    assert 2<=s<d and d>=32 and b>=2**18*d**8 and 512*d**5*w<=b
    assert c%2==0 and s*d+w<c
    # Ceiling of 3d sqrt(b(1+b/r)), without floating point.
    a = 9*d*d*b*(b+r)
    u = isqrt((a-1)//r)+1
    assert (u-1)**2*r<a<=u**2*r
    D = u+d*(B+s)
    t = 2*d*d*(D+6*d)
    N = b-t-B
    assert (t+B)*16*d<b
    assert 9*d*d*N*(N+r)<=r*(D-d*(B+s))**2
    assert (512*d**4)**2<=r and 3*g(s)<=r
    assert 2*(d*c+1)<=b*b
    assert 2*d**3*s+12*d**3+2*d*d<=3*d**4
    assert (2*d**3+1)*(2*d+2)<=5*d**4
    # At the two extremes of rho the projection inequalities are linear.
    for rho in (0,D):
        L = D+6*d-rho
        t0 = (2*d-2)*L
        assert d*(t0+rho)<=t+rho and t-t0>=d*(d-1)
    return (t+B)*10**6//b


def endpoints():
    low, high = Q(2718,1000), Q(2719,1000)
    partial = sum(Q(1,factorial(i)) for i in range(8))
    assert low<partial and partial+Q(9,8*factorial(8))<high
    assert high**5 < 4**4  # log(2)>5/8
    y = 3000
    assert 48*high**280*y < low**(y//8)
    assert low**(y//2)>8*high**280*y*y
    assert (500*32**3)**3<low**y and (200*32**3)**2 * 4**31<low**y
    assert 4*32**3<low**(5*y//8)
    assert 2**18<6**8 and 512<6**5
    assert (512*32**4)**2<=g(32)
    assert Q(33,32)**8<3
    print('log endpoint and first dimension checked:',y,32)


def family(s):
    d = s+1
    b = (8*d)**8
    a,c = b-1,b+s
    u = b//(4096*d**5)
    l = u+s*d//2
    w = 2*(l+u)
    assert s%2==0 and b-d-u-l>=0
    assert l*(c+2)+(b-d-u-l)*c+u*(c-2)==a*b
    assert (s+2)*l+(b-d-u-l)*s+(s-2)*u==s*b
    assert s*((2*s+2)*w+d)<=c and a-(2*s+2)*w>=s*(s-1)
    loss = test(s,d,b,w)
    print('s, b, modified long rows, degree cost per million, g_d >= b:',
          s,b,u+l,loss,g(d)>=b)


if __name__=='__main__':
    endpoints()
    count = worst = 0
    for d in range(32,101):
        for s in (2,d//2,d-1):
            for b in (2**18*d**8,g(d),g(d)**2):
                b += (b+s)%2
                for w in (0,1,b//(512*d**5)):
                    cost = test(s,d,b,w)
                    worst = max(worst,cost)
                    count += 1
    print('finite inputs, maximum cost per million:', count,worst)
    for s in (32,34,48,64,100,256,1024):
        family(s)
