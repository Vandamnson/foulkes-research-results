"""Check the finite margin, the logarithmic range, and positive examples."""
from fractions import Fraction as Q
from math import factorial, comb, isqrt


def ceil_root(value,deg):
    lo,hi = 0,1
    while hi**deg<value:
        hi *= 2
    while lo+1<hi:
        t = (lo+hi)//2
        if t**deg<value:
            lo = t
        else:
            hi = t
    return hi


def threshold(s,d):
    g = comb(2*s-1,s)
    return max((500*d**3)**3,(200*d**3)**2*g)


def test(s,d,b):
    assert b>=threshold(s,d)
    g = comb(2*s-1,s)
    a = b-d+s
    w = b//(4*d**3)
    R = 0
    if s==3:
        R = ceil_root(14**3*b*b,3)
        assert R**14>=14**14*b**9
    if s>=4:
        R = isqrt(25*b*g-1)+1
        assert R**2>=25*b*g
    assert 32*d**3*R<=b
    if s>=3:
        K = comb(2*d-1,d)-d*d-d-1
        assert K>=(14 if s==3 else 2*g)
        if s<=4 and d<=5 and b<10**40:
            assert comb(K+R,K)>=comb(a+g-1,g-1)
    L0 = d-s if s==2 else d*(w+2*R+2*d*d)
    j = b//(16*d**3)
    L = L0+d*j
    B = (2*d+2)*w+(2*d-2)*L
    assert d*(B+s)<=b+s and b-B>=d*(d-1)
    assert s*d+w<b+s
    return j+1


def logarithmic():
    y = 3000
    lo,hi = Q(2718,1000),Q(2719,1000)
    partial = sum(Q(1,factorial(i)) for i in range(8))
    assert lo < partial and partial + Q(9,8*factorial(8))<hi
    d = 3*hi**280*y
    assert (500*d**3)**3<lo**y
    assert 200**2*3**6<lo**20 and 108<lo**5
    assert (lo**(y//2)-y-1)/4>hi**280*y*y
    assert 8*(y+1)<lo**y
    assert 4**800*y**6<lo**(y-1700)
    print('log endpoint, certified admissible s:',y,800)


def positive(s,d):
    assert s*d%2==0
    b = threshold(s,d)
    b += (b+s)%2
    q = d-s
    a = b-q
    c = b+s
    r = b//(32*d**3)
    l = r+s*d//2
    middle = b-d-r-l
    assert middle>=0 and c%2==0
    assert l*(c+2)+c*middle+r*(c-2)==a*b
    assert (s+2)*l+s*middle+(s-2)*r==s*b
    w = 4*r+s*d
    assert w<=b//(4*d**3)
    assert s*((2*s+2)*w+d)<=c and a-(2*s+2)*w>=s*(s-1)
    factor = test(s,d,b)
    print('s, d, b, r, guaranteed factor:',s,d,b,r,factor)


if __name__=='__main__':
    logarithmic()
    count = 0
    for s in range(2,41):
        for q in (1,2,3,5,11,51):
            d = s+q
            t = threshold(s,d)
            for b in (t,t+1,t*17,10**50*t):
                test(s,d,b)
                count+=1
    print('finite estimates:',count)
    for d in range(3,51):
        for w in (0,1,d,10**6):
            b = (2*d*d+2*d)*w+2*d*(d-1)*(d-2)+2*(d-1)
            B = (2*d+2)*w+(2*d-2)*(d-2)
            assert d*(B+2)==b+2 and b-B>=d*(d-1)
    print('two-row endpoints:',48*4)
    for s,d in ((2,3),(3,4),(4,5),(8,10),(16,31),(36,37)):
        positive(s,d)
