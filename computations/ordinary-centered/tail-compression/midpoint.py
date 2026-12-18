"""Numerical checks of Poisson counts and the moving lattice cutoff."""
from fractions import Fraction as Q
from math import fsum,exp,log,pi,sqrt
import numpy as np
from scipy.special import log_ndtr
from scipy.optimize import brentq
assert __debug__


def arcs():
    rng=np.random.default_rng(2382141)
    trials=0
    for n in [3,6,12,33,64]:
        for sample in range(8):
            ang=rng.uniform(-pi,pi,n)
            units=np.exp(1j*ang)
            U=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))[0]
            V=U[:,1:]
            A=V.conj().T@(units[:,None]*V)
            a=np.linalg.eigvals(A)
            radius=rng.uniform(.2,.999)
            for left,right in np.sort(rng.uniform(-pi,pi,(40,2)),axis=1):
                def count(x):
                    # Integrate each smoothed Poisson kernel using its argument primitive.
                    return (len(x)*(right-left)/2+np.angle(1-radius*np.exp(-1j*right)*x).sum()
                           -np.angle(1-radius*np.exp(-1j*left)*x).sum())/pi
                def phase(h):
                    z=radius*np.exp(-1j*h)
                    return np.angle(np.sum(np.abs(U[:,0])**2/(1-z*units)))
                diff=count(a)-count(units)
                assert abs(diff)<2
                assert abs(diff-(phase(right)-phase(left))/pi+(right-left)/(2*pi))<1.e-8
                trials+=1
    print('Smoothed arc differences and resolvent arguments:',trials)


def tilt(z):
    def zero(t):
        return t-exp(-.5*(z-t)**2-.5*log(2*pi)-log_ndtr(z-t))
    t=brentq(zero,0,1/z)
    return t,float(.5*t*t+log_ndtr(z-t))


def lattice(k):
    r=k*k
    v=Q(2*k*r*(r-k),r*r-1)
    d=k+round(k**.25)
    x=sqrt(v)
    g=d-k+.5
    z=g/x
    t,f=tilt(z)
    t0,f0=tilt((g-.5)/x)
    logmass=fsum(log((r-j)/(2*r-j)) for j in range(1,k+1))
    midpoint=[]
    plain=[]
    withscale=[]
    for m in range(d+1):
        y=(m-k)/x
        size=k*r-m
        num=k*r*r-2*r*m+m*m-Q(size**2,r-1)
        num+=k*r*(r-1-k)-(r-2*k)*m
        rel=float(num/(r*(r-2))/v-1)
        scale=sqrt(1+rel)
        # Compute the increment without subtracting two close values of f.
        du=(y/(r-1)-z*rel/(scale+1))/scale
        ti,fi=tilt(z+du/2)
        t1,f1=tilt(z+du)
        increment=du*(t+4*ti+t1)/6
        if k<=64:
            assert abs(increment-(f1-f))<5.e-10
        midpoint.append(exp(logmass+t*y-f))
        plain.append(exp(logmass+t0*y-f0))
        withscale.append(exp(logmass+(r-1)*increment-f))
        logmass+=log((k+m)*(r-m)/((m+1)*(2*r-m-k-1)))
    err=[fsum(a)-1 for a in (plain,midpoint,withscale)]
    print('%5d  %.6f  % .7f  % .7f  % .7f'%(k,z,*err))
    return err


if __name__=='__main__':
    arcs()
    print('Tail shape (r^k), r=k^2. Errors are masses minus one.')
    print('    k   cutoff u    integer    midpoint    moving Q')
    results=[lattice(k) for k in (16,32,64,128,256,512,1024,2048,4096)]
    assert all(abs(row[1])<abs(row[0]) for row in results)
    assert abs(results[-1][2])<.25*abs(results[0][2])

