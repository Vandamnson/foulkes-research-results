"""Independent local contour diagnostic, checked against exact integer coefficients."""
from math import comb,exp
from fractions import Fraction as Q
import numpy as np
from edge import row,dim
assert __debug__


def ratio(n,tau,nodes,window):
    m=round(n**1.5)
    N=n-3
    D=dim(n)
    delta=(dim(n+tau)-D)/D
    q0=m/(m+N)
    t=1+delta
    s=(m*(m+N)/N)**.5
    z,w=np.polynomial.legendre.leggauss(nodes)
    theta=z*window/s
    q=q0*np.exp(1j*theta)
    x=q/t
    a=x/(1-x)
    # Single slot multiplied by (1-q)/D. Last monomial enforces the cap.
    small=(tau*(2*n+3)*a+a*(1+2*a))/(2*D)
    if tau<0: small-=x**(n+3)/((1-x)**2*D)
    change=small-delta*a*(1+small)
    B=np.exp(-1j*m*theta-N*np.log(1-q0*np.expm1(1j*theta)/(1-q0)))
    A=np.exp(n*np.log1p(change)-3*np.log(1-delta*a))
    return (w@(B*A)).real/(w@B).real


def main():
    print('n, identity term / leading prediction by local quadrature')
    print('               ordinary    deficit')
    for n in (100,200,400,1600,6400,25600,102400,409600,1638400):
        m=round(n**1.5)
        D=dim(n)
        out=[]
        for tau in (-1,1):
            D1=dim(n+tau)
            V=Q(dim(n+2*tau)*D,D1**2)-1
            test=ratio(n,tau,100,13)
            alt=ratio(n,tau,160,17)
            assert abs(test-alt)<2e-8,(n,tau,test,alt)
            if n<=400:
                base=D**n*comb(n-3+m-1,m)*Q(D1,D)**m
                exact=float(row(n,n,m,tau,False)/base)
                assert abs(test-exact)<1e-9,(n,tau,test,exact)
            out.append(test*exp(-float(V*m*m/(n-3))))
        print('%10d    %9.5f  %9.5f'%(n,*out))
    assert max(abs(x-1) for x in out)<.01


if __name__=='__main__':
    main()

