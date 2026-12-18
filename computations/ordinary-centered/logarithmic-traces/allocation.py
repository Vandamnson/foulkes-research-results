"""Independent simplex quadrature of the tilted allocation identities and lattice limit."""
from itertools import product
from math import sqrt,pi
from numpy.polynomial.legendre import leggauss
import numpy as np
from scipy.optimize import brentq

assert __debug__


def weights(order):
    x,w=leggauss(order)
    return (x+1)/2,w/2


def integral(z,h):
    """First integrate the allocation at each total using simplex stick lengths."""
    t=len(h)
    u,W=weights(180)
    c=u*(z+15.)
    W*=(z+15.)/sqrt(2*pi)
    # Put extra nodes on sections having widely differing rates.
    v,R=weights(32 if t<4 else 17)
    index=np.array(list(product(range(len(v)),repeat=t-1)))
    left=np.ones(len(index))
    simplex=np.empty((len(index),t))
    jac=np.ones_like(left)
    for i in range(1,t):
        p=index[:,i-1]
        simplex[:,i]=left*v[p]
        jac*=left*R[p]
        left-=simplex[:,i]
    simplex[:,0]=left
    kernel=np.exp(-np.outer(c,simplex@h))*jac
    den=kernel.sum(axis=1)
    mean=c[:,None]*(kernel@simplex)/den[:,None]
    y=z-c
    b=W*den*c**(t-1)*np.exp(-y*y/2)
    def test(x):
        return y@(b*np.exp(x*y))
    beta=brentq(test,0,t/z+1)
    p=b*np.exp(beta*y)
    mass=p.sum()
    p/=mass
    m=p@mean
    var=p@y**2
    cov=-((p*y)@mean)
    assert abs(m.sum()-z)<1.e-9
    assert np.all(m[1:]<=m[:-1]+1.e-9)
    assert abs((beta+h)@m + var-t)<1.e-8
    assert 0<var<=1+1.e-9
    return np.log(mass),beta,var,m,cov


def mesh(z,h,beta,delta):
    """Lattice of all nonnegative p_i, grouped by the integer total."""
    size=int((z+11)/delta)+1
    g=np.arange(size)*delta
    c=np.ones(size)
    parts=[]
    for k in h[1:]:
        v=np.exp(-k*g)
        parts=[np.convolve(u,v)[:size] for u in parts]+[np.convolve(c,g*v)[:size]]
        c=np.convolve(c,v)[:size]
    y=z-g
    b=np.exp(beta*y-y*y/2)*delta**len(h)/sqrt(2*pi)
    mass=b@c
    return np.log(mass),(b*y)@c/mass,np.array([b@u/mass for u in parts])


def main():
    cases=meshcases=0
    for rates in [[0.,0.],[0.,1.7],[0.,7.5],[0.,0.,0.],[0.,.25,2.],
                  [0.,.75,.75],[0.,0.,.12,.5]]:
        h=np.array(rates)
        for z in [.23,1.,2.4,4.5]:
            f,beta,var,m,cov=integral(z,h)
            eps=1.e-5*z
            left=integral(z-eps,h)
            right=integral(z+eps,h)
            assert abs((right[0]-left[0])/(2*eps)-beta)<1.e-7
            assert abs(((right[1]-left[1])/(2*eps)-1)*var+1)<1.e-7
            assert max(abs(((right[3]-left[3])/(2*eps))*var-cov))<1.e-7
            cases+=1
            if z>=1.:
                def error(step):
                    f1,y,u=mesh(z,h,beta,step)
                    return max(abs(f1-f),abs(y),max(abs(u-m[1:])))
                e=error(.04)
                assert error(.01)<.4*e
                meshcases+=1
    print('Allocation moments, minimizers and derivatives:',cases,'laws')
    print('Finer integer mesh improves mass and moment error:',meshcases,'cases')


if __name__=='__main__':
    main()

