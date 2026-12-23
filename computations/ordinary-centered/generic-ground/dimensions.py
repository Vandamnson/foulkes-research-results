"""Independent rational bounds on logarithms of the binomial dimensions."""
from fractions import Fraction as Q
from math import comb
from bounds import g, test


def log_small(x):
    # 1 <= x <= 2. Expand twice arctanh((x-1)/(x+1)).
    y = (x-1)/(x+1)
    assert 0<=y<=Q(1,3)
    power,lo = y,Q(0)
    for j in range(12):
        lo += 2*power/(2*j+1)
        power *= y*y
    return lo,lo+2*power/(25*(1-y*y))


L2,U2 = log_small(Q(2))


def log_interval(n,m=1):
    assert n>=m>0
    shift = n.bit_length()-m.bit_length()
    if n<m<<shift:
        shift -= 1
    lo,hi = log_small(Q(n,m<<shift))
    return lo+shift*L2,hi+shift*U2


def symmetric_dimension(n,r):
    # n-th symmetric power on r variables. The binomial term at its
    # mode has probability between 1/(n+r) and 1.
    a,b = n,r-1
    x,y = log_interval(a+b,a)
    u,v = log_interval(a+b,b)
    return a*x+b*u-log_interval(a+b+1)[1], a*y+b*v


def check(d,s,b):
    b += (b+s)%2
    test(s,d,b,b//(512*d**5))
    a,c = b-d+s,b+s
    r = g(d)
    # Take even less free degree than proved necessary.
    N = b-(b+16*d-1)//(16*d)
    target_lo = symmetric_dimension(N,r)[0]
    source_hi = symmetric_dimension(a,g(s))[1]
    loss_hi = U2+d*d*log_interval(d*c+1)[1]
    exponent_hi = r*log_interval(b+r,r)[1]
    margin = (target_lo-source_hi-loss_hi)/exponent_hi
    assert margin>Q(1,4)
    print('d, s, b bits, r >= b, certified lower log ratio per thousand A:',
          d,s,b.bit_length(),r>=b,int(margin*1000))


if __name__=='__main__':
    for n in range(1,12):
        for r in range(2,15):
            l,u = symmetric_dimension(n,r)
            l0,u0 = log_interval(comb(n+r-1,n))
            assert l<=l0<=u0<=u
    print('small binomial comparisons:',11*13)
    for d in (32,40,64,128):
        for b in (2**18*d**8,g(d),g(d)**2):
            check(d,d-1,b)
    check(50,2,2**18*50**8)
