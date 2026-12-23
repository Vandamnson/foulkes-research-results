"""Rational margin checks for the very conservative constants of Tilt.md."""
from fractions import Fraction as Q
from math import comb, factorial


def ten(k):
    return Q(10)**k


lo,hi = Q("2.718"),Q("2.719")
j0 = ten(-40)  # j/b^(1/4)
R = ten(-32)
eta = ten(-150)
z = ten(-200)  # b^(-1/4) <= z


def endpoint():
    p = sum(Q(1,factorial(k)) for k in range(12))
    assert lo < p and p+Q(13,12*factorial(12)) < hi
    y = 2000
    assert lo**y > ten(800)
    assert 2*hi**280*y < 9*ten(-41)*lo**(y//4)
    assert j0**2*z**2 < eta and j0*z**3 < eta
    assert j0*z**2 < eta  # j^(3/2)/b <= j^2/b, also smaller than eta
    assert 3*Q(".9")>Q(5,2)
    assert Q(10,27)-Q(".01")-40*eta>Q(1,4)
    print("log endpoint and comparison margin",y)


def derivative_bounds():
    q = Q(".7")
    assert (1+4*q+q*q)/(1-q)**4 < 600
    assert Q(2,3)/(1-Q(".01")) < q
    assert 2*Q(100,99)*40**4*600 < ten(11)
    # (k+1)^2<=4^k, (1+60k)^4<=61^4*16^(k-1).
    assert 2*4*2*Q(100,98)*61**4 + 3*Q(100,99)*2**4 < ten(12)
    assert 4*2*Q(100,98)*16 < ten(12)
    assert 2*R*ten(12)<Q(".01")
    assert 5*sum((5*ten(12))**i for i in range(5))<ten(54)
    K = ten(67)
    assert ten(12)*ten(54)<K
    # Sum of k u^(k-1), k>=2, with u=2K*w/b.
    u = 2*K*eta
    assert K*((1-u)**(-2)-1)<=8*K*K*eta<Q(1,2)
    assert 24*(ten(54)+16*K*K*eta)<ten(60)
    assert lo**40 > 2*ten(12)
    assert Q(1,2)/(1-eta/2)**2<=1
    print("activity and derivative bounds passed")


def matrix_bounds():
    p_over_b = j0**2*z**2
    assert ten(11)+ten(60)*eta+ten(8)*p_over_b<ten(12)
    assert 2*R*ten(11)+ten(60)*eta+ten(8)*p_over_b<Q(".01")
    assert 32**4<ten(8)
    assert Q(".99")*Q(".6")-Q(".01")>Q(1,2)
    assert 2*Q("1.4")+Q(".01")<4
    assert j0*z**3+ten(60)*eta+2*eta+p_over_b<ten(-85)
    assert 2*ten(-85)+2*(2*eta+p_over_b)<ten(-83)
    assert 4*eta+2*ten(-170)<ten(-145)
    assert 100*j0*z < R
    assert ten(12)*100**4*j0**4<=ten(-140)
    assert 4*3*ten(12)*j0**2/6<Q(".001")
    assert 100**2/8 > 100 and lo**100>10**6
    # log b <= sqrt(b). Gaussian normalization and all losses are
    # dominated by 20*p*log(b), where p=j^2.
    assert 20*j0**2 + ten(-145) + 40*eta < ten(-71)/2 < R**2/4
    assert Q(1,30000)>ten(-6)
    assert Q(1,3)*Q(1,49)>Q(1,300)
    assert Q(".92")/5-Q(".08")>ten(-6)
    print("saddle, matching and contour margins passed")


def family(s,nu):
    g = comb(2*s-1,s)
    b = 2*(g//8)+nu
    d = s+1
    c,a = b+s,b-1
    m = b//(10**152*s)
    h,v,e = 2*s*m,s*(m+d),s*m
    assert b>=2**(s-4)>hi**2000
    assert b >= 10**160*d**4
    assert a-3*s>0 and m>0 and 0<e<c-2*m
    assert 2*g>=5*b and (c%2)==nu
    assert h+v<=eta*b and e+v-h==s*d
    assert s*(c+m+d)+(a-3*s)*c+s*(c-2*m)+e==a*b
    assert 10000*(h+v)**2>b and e**2>b
    print(s,nu,b.bit_length(),(h+v)*10**152//b,e*10**153//b)


if __name__=="__main__":
    endpoint()
    derivative_bounds()
    matrix_bounds()
    print("s parity bits(b) floor(10^152 w/b) floor(10^153 e/b)")
    for s in [4096,5000,8192,12000]:
        for nu in (0,1):
            family(s,nu)
