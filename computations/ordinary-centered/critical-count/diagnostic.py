"""Independent uncentered equal-tilt diagnostics and count cumulants."""
from math import pi,sqrt
from scipy.optimize import brentq
import numpy as np
assert __debug__
zeta2=pi**2/6
zeta3=1.202056903159594
zeta4=pi**4/90


def pressures(u,z):
    h=np.arange(1,1+int(48/u))
    x=np.exp(-u*h)
    y=z**h
    r=-np.expm1(-u*h)
    count=(y*x*(2-x)/r**2).sum()
    m=(y*x/r**3).sum()
    return m,count


def tilt(a):
    m=round(zeta3*(a/zeta2)**1.5)
    b=a+1
    def solve(z):
        u=brentq(lambda t:pressures(t,z)[0]-m,0.01/sqrt(a),5)
        return u,pressures(u,z)[1]
    z=1.
    if solve(1.)[1]>b:
        z=brentq(lambda s:solve(s)[1]-b,0.1,1.)
    u,k=solve(z)
    assert abs(pressures(u,z)[0]-m)<m*1e-7
    assert k<=b*(1+1e-7) and (z==1 or abs(k-b)<1e-6*b)
    ratio=z/(2*(-np.expm1(-u))**4)
    print('%7d   %.7f  %.7f  %.7f        %.7f'%(
          a,z,u*sqrt(a/zeta2),k/b,ratio*2*zeta2**2/a**2))


def cumulants(A,B):
    # Nonempty modes (i,j), radius exp(-i/A-j/B), z=1.
    # k-th cumulant = sum_{h>=1} h^{k-1}*(prod(1-e^{-h/scale})^{-1}-1).
    k=np.zeros(4)
    for start in range(1,48*A+1,50000):
        h=np.arange(start,min(start+50000,48*A+1),dtype=float)
        x=np.exp(-h/A)
        y=np.exp(-h/B)
        w=(x+y-x*y)/((-np.expm1(-h/A))*(-np.expm1(-h/B)))
        for i in range(4):
            k[i]+=w.sum()
            w*=h
    return k[0]/(A*B),k[1]**0.5/A,k[2]/k[1]**1.5,k[3]/k[1]**2


if __name__=='__main__':
    print('a       site z      u*sqrt(a/zeta2)  count/b   tilt factor / limit')
    for a in (6,8,10,12,16,20,24,30,100,1000,10000,100000,1000000):
        tilt(a)
    print('A        B     mean/(AB)   sd/A       skewness    excess kurtosis')
    for kind in (0,1):
        for t in ((2,4,8,16,32,64,128) if kind==0 else (2,4,8,16,32,64)):
            A,B=(t*t,t*t) if kind==0 else (t**3,t)
            values=cumulants(A,B)
            print('%6d %5d   %.6f   %.6f   %.6f   %.6f'%((A,B)+values))
        if kind==0:
            assert values[2]<0.25 and values[3]<0.1
        else:
            assert abs(values[2]-2*zeta3/zeta2**1.5)<0.02
            assert abs(values[3]-6*zeta4/zeta2**2)<0.03
    print('Unequal limits %.6f   %.6f   %.6f   %.6f'%(
          zeta2,sqrt(zeta2),2*zeta3/zeta2**1.5,6*zeta4/zeta2**2))

