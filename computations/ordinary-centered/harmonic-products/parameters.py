"""Numerical gradient and pressure checks on two slices of the analytic arguments."""
import numpy as np
from math import comb,factorial,log
from scipy.optimize import root
assert __debug__


def finite(s,eps,x,zeta):
    # r=3, p=q=1, y=1, v_2=v_3. The first coordinate is Beta(1,2).
    def calculate(params,N):
        h,w=params[:2],params[2]
        t=np.arange(111)[:,None]
        g,b=np.polynomial.legendre.leggauss(N)
        u=(g+1)/2
        weights=(1-u)*b
        v=h[0]*u+h[1]*(1-u)
        e=np.exp(v+w*t)
        if eps==1:
            assert s*e.max()<1 and w<0
        pressure=-eps*np.log1p(-eps*s*e)/s
        mass=e/(1-eps*s*e)
        grad=np.array([np.sum(mass*weights*u),np.sum(mass*weights*(1-u))/2,
                       np.sum(mass*weights*t)])
        if eps==1: grad[:2]+=zeta/(-h-log(s))
        return grad-np.array([x,(1-x)/2,1]),np.sum(pressure[1:]*weights)
    def unpack(k):
        if eps==1: return np.r_[-np.exp(k[:2])-log(s),-np.exp(k[2])]
        return np.r_[k[:2],-np.exp(k[2])]
    v0=np.array([0.,0.,-.3])
    res=root(lambda k:calculate(unpack(k),64)[0],v0,tol=1e-11)
    v=unpack(res.x)
    diff,gap=calculate(v,108)
    assert res.success and abs(diff).max()<1e-8 and gap>3*zeta
    loss=0. if eps==-1 else np.sum([1,2]*np.array(zeta/(-v[:2]-log(s))))
    print('%+d  %.2f  %.2f  %8.5f   %8.5f    %8.5f   %8.5f   %8.5f'%
          (eps,s,x,*v,loss,gap-3*zeta))


def reduced(sigma):
    # r=3, p=2, equal proportions, y=(1,1), v=0, w=(-u,-u).
    C=10000
    def evaluate(z):
        h,u=z[0],np.exp(z[1])
        j=np.arange(1,30)
        coeff=np.exp(h*j-(j-1)*log(C))/j
        total=np.zeros(3)
        for k in range(3):
            term=(coeff*comb(2,k)*sigma**(2-k)*(1-sigma)**k
                  *factorial(k+1)/(2*(j*u)**(2+k)))
            total+=np.array([term.sum(),(term*j).sum(),(term*(k+2)/u).sum()])
        return total
    res=root(lambda z:evaluate(z)[1:]-[1,2],[0.,.25],tol=1e-11)
    assert res.success
    h,u=res.x[0],np.exp(res.x[1])
    value,g0,g1=evaluate(res.x)
    assert abs(g0-1)+abs(g1-2)<1e-9 and h<log(C)
    def discrete(L):
        D=round(L/(1-sigma)) if sigma!=1 else L**2
        d=D-L
        k=np.arange(0,60*L+1,dtype=float)
        vol=(k+1)*(d+k+1)*(d+k+2)/(2*L**2*D**2)
        e=np.exp(h-u*k/L)
        return -C*(vol*np.log1p(-e/C)).sum()
    errs=[abs(discrete(L)-value) for L in [40,400,4000]]
    assert errs[2]<errs[1]<errs[0] and min(errs)<.005
    print('%4.2f  %8.5f  %8.5f  %8.5f  %10.7f  %10.7f  %10.7f'%
          (sigma,h,-u,value-h+2*u+log(C),*errs))


if __name__=='__main__':
    print('Finite density, deficit one per site. Last column uses the weaker source bound.')
    print('sgn    s    x1       v1         v2           w    reserve   pressure gap')
    for s,eps,x,zeta in [(.5,-1,1/3,0),(.5,-1,.45,0),(.5,1,.65,.003),
                         (2.,1,1/3,.003),(2.,1,.7,.003)]:
        finite(s,eps,x,zeta)
    print('Reduced sites. Absolute pressure errors at L=40,400,4000.')
    print('sigma      h         w       rate      error40     error400    error4000')
    for sigma in [0.,.25,.5,.75,1.]: reduced(sigma)

