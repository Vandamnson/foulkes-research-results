"""Finite cap checks on both sides of W=a and scalar tangent tests."""
from math import exp, expm1, fsum, log, sqrt
from finite import solve
assert __debug__


def scalar(d,X,s,N):
    # Log Gaussian polynomial and its first two derivatives in N.
    h = s/X
    p = [1/expm1(h*(N+j)) for j in range(1,d+1)]
    value = fsum(log(-expm1(-h*(N+j)))-log(-expm1(-h*j)) for j in range(1,d+1))
    slope = h*fsum(p)
    curvature = h*h*fsum(x*(1+x) for x in p)
    return value, slope, curvature


def tangent():
    print('a N z Lambda sigma A_rounded A_at_one_scalar_width')
    for a in (500,4000,16000):
        s = 1.1
        X = a/log(a)
        d = a-2
        for N in (sqrt(X)+.3, .7*X+.4, .47*a+.15):
            y,g,b = scalar(d,X,s,N)
            z = exp(-g)
            # Integral comparison immediately after (31).
            def r(t):
                return expm1(-s*t/X)/expm1(-s*(t+d)/X)
            assert r(N) < z < r(N+1)
            width = 1/sqrt(b)
            Y = a/(X*z)
            sigma = sqrt(a*(1+log(min(Y,1/(1-z)))))
            def A(J):
                yy,_,_ = scalar(d,X,s,J)
                val = yy-y-g*(J-N)
                assert val <= 1e-9, (a,N,J,val)
                return exp(val)
            for J in (0,1,a//2,a,round(N),round(N+min(width,sigma))):
                A(J)
            print(a,f'{N:.2f} {z:.6f} {width:.3f} {sigma:.3f}',
                  f'{A(round(N)):.6f} {A(N+width):.6f}')


def main():
    print('r=2 g=1 no exceptional rows in source')
    print('a B q W/a S T')
    below = above = 0
    for a,B,q in ((10,30,23),(14,56,45),(18,102,72),(20,124,94),(22,148,111)):
        assert a*(a+1)-B-q-2*(a-3) >= B >= q
        W = ((B-2)*(q-2))**(1/3)
        S,T = solve(a,B,q)
        assert T>S>0
        print(a,B,q,f'{W/a:.5f}',S,T)
        below += W<a
        above += W>a
    assert above and below
    tangent()


if __name__=='__main__':
    main()
