"""Numerical diagnostics for the pure-axis shift and the sector with positive secondary count.
The count equation uses prescribed real radii. No rounding of the spatial
slopes to a partition, and no interpretation as exact multiplicities.
"""
from math import exp,expm1,log,log1p,fsum
assert __debug__


def sum_ray(p,l,n):
    return -expm1(-p*l*n)/(-expm1(-p*l))


def extra(z,p,v,f):
    # One secondary letter. Truncate the geometric log powers and the
    # secondary powers independently. v<=.5 and withheld tails < 1.e-22.
    X=[]
    for l in range(1,110):
        u=(z*v)**l
        if u<1.e-30:break
        for j in range(1,min(f,110)+1):
            y=(z*v**j)**l
            if y<1.e-30:break
            X.append(y*sum_ray(p,l,f-j+1))
    return fsum(X)


def at_radius(a,lam,v):
    p=lam*log(a)/a
    powers=[exp(-p*i) for i in range(a+1)]
    # Count target exactly a in the real model. Solve for the negative log.
    lo,hi=0.,4.
    for _ in range(57):
        t=(lo+hi)/2
        z=exp(-t)
        L=fsum(1/(1-z*x)-1 for x in powers)
        J=extra(z,p,v,a)
        if L+J>a:lo=t
        else:hi=t
    assert abs(L+J-a)<1.e-7
    h=round(L)
    s=-expm1(-p*h)/(-expm1(-p*(h+a)))
    assert abs(s-z)<=5*p/(-expm1(-p*a))**2
    # Compare the two derivatives from Axis (7).
    grad=fsum(i*z*x/(1-z*x) for i,x in enumerate(powers))
    chord=fsum(i/expm1(i*p)-(h+i)/expm1((h+i)*p)
               for i in range(1,a+1))
    assert abs(chord-grad)<10*a*(1+log(a))
    # Central coefficient of the pure subsystem, checked independently
    # against its count tilt and the adjacent ratio.
    central=fsum(log1p(-exp(-p*(h+i)))-log1p(-powers[i])
                 for i in range(1,a+1))+h*log(z)
    mass=exp(central+fsum(log1p(-z*x) for x in powers))
    assert a**(-3)<mass<1.
    Cplus=exp(-fsum(log1p(-v**k) for k in range(1,110)))
    Czero=1/(1-v)
    assert Cplus/Czero>=1+v*v
    site=exp(-p*(h+1))*(-expm1(-p*a))/(-expm1(-p*(h+1)))
    layer=expm1(-fsum(log1p(-z*exp(-p*(a+1-j))*v**j)
                      for j in range(0,min(110,a+2))))
    sratio=site/(exp(-p*(a+1))*Cplus)
    dratio=layer/(exp(-p*(a+1))*Czero)
    print(a,lam,'%.7g %.6f %.6f %.6f %.6f'%
          (1-z,abs(chord-grad)/a**1.5,mass,sratio,dratio))
    return sratio,dratio


if __name__=='__main__':
    print('a w/log(a) 1-z  scaled slope discrepancy  mass  central site factor ratio  layer ratio')
    for l in (.6,1.,1.8):
        for a in (256,2048,16384,65536):
            x,y=at_radius(a,l,.375)
        assert abs(x-1)<.01 and abs(y-1)<.01

