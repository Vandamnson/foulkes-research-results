"""Rational worst-case margins and integral members of the two families."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt


def exponential(t):
    # Bounds on exp(t) for 0 <= t <= 1 by Taylor series with geometric tail.
    assert 0 <= t <= 1
    base = sum(t**i/factorial(i) for i in range(13))
    return base, base + t**13/factorial(13)/(1-t/14)


lo, hi = exponential(Q(1))
assert Q("2.718") < lo < hi < Q("2.719")


def torus():
    # j <= z/10^4, z=b^(1/4)>=10^4.  In particular log(4b) <= z,
    # checked at the left endpoint and increasing in margin thereafter.
    assert lo**100 > 4*10**16
    l = Q(49,100)
    a = Q(1,10000)
    # log remainder on the circle of radius 1/2.
    r = exponential(Q(1,2))[1]-1
    assert r/(1-r/2) < 1
    assert 100*a*a <= Q(1,10**6)
    assert 2**4/(1-2*100*a*a) < 100
    quartic = 4*10**5*100**4*a**4
    assert quartic <= Q(".004")
    cubic = 130*a*a/Q(".7")**3
    assert cubic < Q(".001")
    assert 100**2*a**4 < Q(".001")  # j R^2
    # Exponential tails and the central-chart error budget.
    assert l/(5*16*1000**2) > Q(1,2*10**8)
    assert Q(1,2*10**8)/a**3 > 4
    t = Q(".1")
    assert t*t/2-t**4/24-Q(".004")**2 > Q(".004")
    assert 8*t*t < 1 and 2640*Q(".004")**2 < 1
    assert l*100**2/40 > 100 and lo**10 > 1000*20
    total = exponential(quartic)[1]-1 + cubic + Q(".005") + 1/(40*l)
    assert total < Q(".1")
    print("relative upper bound for central and tail errors < 1/10")
    print("quartic bound",quartic,"cubic bound",cubic)


def finite():
    # z=b^(1/4), z >= 10^4, j,d <= a z, w <= v z^2, e <= h z^2.
    a,v,h = Q("0.0001"),Q("0.01"),Q("0.011")
    assert a*a+v < h
    assert (a*a+v)*a*a < Q(".02")   # (d+w)/b
    trace = 6*v*a*a+2*h*(h+a*a)
    assert trace < Q(".05")
    loss = 18*a*a*v/Q(".98")
    assert loss < Q(".5")
    # Source coding, changing the ground count, and the Gaussian prefactor.
    assert a**3 + (a+3*a)*v + h*a < v
    assert (a*a+v)*a*(1+2*a) < v
    assert a**3 + 2*a**3 < v
    assert exponential(Q(".57"))[1] < Q(9,5)
    assert Q(".98")*Q(".57")-Q(".03")>Q(".5")
    print("trace/b <=",trace,"loss <=",loss)


def gaps():
    y = 1200
    assert 40000*hi**280*y < lo**(y//4)
    assert 8*hi**280*y*y < lo**(y//2)
    assert hi**3 < 2**5
    assert 2**18*(2*y)**8 < lo**y
    assert 512*(2*y)**5 < 100*lo**(y//2)
    assert (500*32**3)**3 < lo**y
    assert (200*32**3)**2 * 4**31 < lo**y
    assert 4*32**3 < 100*lo**(y//2)
    print("logarithmic endpoint checked",y)


def family(s,eta):
    assert s%2==0 and s>=128
    d = s+1
    b = (20000*d)**4+eta
    a,c = b-1,b+s
    u = isqrt(b)//1000
    l = u+s*d//2
    w = 2*(l+u)
    assert c%2==eta and (100*w)**2<=b and b >= 10**16*d**4
    assert (a-s-l-u)>0 and l*(c+2)+(a-s-l-u)*c+u*(c-2)==a*b
    assert 2*b < 2**(s-1) <= comb(2*s-1,s)
    assert (d+1)**4 < 2*d**4
    # Test when the preceding uniform s and w cutoffs are exceeded.
    print(s,eta,b,w, (8*s)**8>b, w**8>b**3)


if __name__=="__main__":
    torus()
    finite()
    gaps()
    print("s parity b w beyond-old-s beyond-old-w")
    for s in [128,256,1024,4096,8192,16384]:
        for eta in range(2):
            family(s,eta)
