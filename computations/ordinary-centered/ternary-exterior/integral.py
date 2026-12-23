"""Evaluate the limiting integral two ways, then test the sign at infinity."""
from math import exp, fsum, log1p, pi
assert __debug__


def direct(h):
    # Composite Simpson quadrature. First integrate to h+42 if h>0.
    n = 16000
    step = (max(h,0)+42)/n
    def f(t):
        return t*log1p(exp(h-t))
    return step/3*(f(0)+f(n*step)+fsum((4 if k%2 else 2)*f(k*step)
                                       for k in range(1,n)))


def series(h):
    if h>0:
        return h**3/6+pi*pi*h/6+series(-h)
    return fsum((-1)**(k-1)*exp(h*k)/k**3 for k in range(1,18001))


def main():
    print('h integral')
    for h in (-4,-1,0,1,4,8,16,32):
        a,b = direct(h),series(h)
        assert abs(a-b)<1e-9*max(1,b)
        print(h,f'{a:.8f}')
    print('rho predicted-slope observed-slope-from-500-to-1000')
    for rho in (.05,1,4,4.49,4.5,4.51,6):
        def reduced(h):
            return 3*(series(h)/rho)**(1/3) - h
        pred = 3/(6*rho)**(1/3)-1
        obs = (reduced(1000)-reduced(500))/500
        assert abs(obs-pred)<4e-5
        if rho!=4.5:
            assert obs*(4.5-rho)>0
        print(rho,f'{pred:.7f}',f'{obs:.7f}')


if __name__=='__main__':
    main()
