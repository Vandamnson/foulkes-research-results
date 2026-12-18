"""Analytic pressure on mixed meshes and a finite lattice diagnostic."""
import numpy as np
from scipy.optimize import root
from math import log
assert __debug__
C=10000
j=np.arange(1,35,dtype=float)


def continuum(x,sigma,h):
    H=x[0]
    u,v,w=np.exp(x[1:])
    # First mesh continuous with simplex mass sigma+(1-sigma)t.
    t=1/(j*u)
    s=1-sigma
    base=t*(sigma**2+2*sigma*s*t+2*s*s*t**2)
    moment=t**2*(sigma**2+4*sigma*s*t+6*s*s*t**2)
    third=h/(-np.expm1(-h*w*j)) if h else 1/(w*j)
    mean=h/np.expm1(h*w*j) if h else 1/(w*j)
    scale=np.exp(j*H-(j-1)*log(C))/(2*j*j*v)*third
    terms=scale*base
    return terms.sum(),np.array([(j*terms).sum(),(j*scale*moment).sum(),
                                 (terms/v).sum(),(terms*j*mean).sum()])


def discrete(x,sigma,h,L):
    H=x[0]
    D=L**2 if sigma==1 else L/(1-sigma)
    d=D-L
    meshes=np.array([1/(1+L),1/(1+L**.5),h or 1/(1+L**.25)])
    u=np.exp(x[1:])
    R=np.outer(j,u*meshes)
    # Geometric generating function and first two moments of the sum.
    mean=1/np.expm1(R)
    variance=mean*(1+mean)
    m=mean.sum(axis=1)+d
    simplex=((m+1)*(m+2)+variance.sum(axis=1))/(2*D**2)
    geo=np.prod(meshes/(-np.expm1(-R)),axis=1)
    return (simplex*geo*np.exp(j*H-(j-1)*log(C))/j).sum()


def run(sigma,h):
    target=[1.,1.,1.,1.-h]
    res=root(lambda x:continuum(x,sigma,h)[1]-target,[0.,0.,0.,0.],tol=1e-11)
    x=res.x
    phi,gradient=continuum(x,sigma,h)
    assert res.success and max(abs(gradient-target))<1e-8 and x[0]<log(C)-1
    rate=phi-x[0]+np.dot(np.exp(x[1:]),target[1:])+log(C)
    errors=[abs(discrete(x,sigma,h,L)-phi) for L in [10**4,10**8,10**12]]
    assert errors[0]>errors[1]>errors[2] and errors[2]<.001 and rate>0
    print('%.2f   %.2f   %9.5f   %.7f   %.7f   %.7f'%(sigma,h,rate,*errors))


if __name__=='__main__':
    print('U1 = L+1, U2 = 1+sqrt(L), U3 = 1/h or 1+L^(1/4) when h=0')
    print('sigma    h       rate     errors at L = 10^4, 10^8, 10^12')
    for sigma in [0.,.5,1.]:
        for h in [0.,.25,.5,.9]:
            run(sigma,h)

